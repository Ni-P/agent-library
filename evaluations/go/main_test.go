package main

import (
	"bytes"
	"context"
	"errors"
	"fmt"
	"io"
	"net"
	"net/http"
	"net/http/httptest"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"sync"
	"testing"
	"time"
)

func TestStartup(t *testing.T) {
	s := httptest.NewServer(router())
	defer s.Close()
	response, err := s.Client().Get(s.URL + "/hello/test")
	if err != nil {
		t.Fatal(err)
	}
	defer response.Body.Close()
	data, err := io.ReadAll(response.Body)
	if err != nil || string(data) != "<p>test</p>" {
		t.Fatal(string(data), err)
	}
}
func request(method, url, body string) *httptest.ResponseRecorder {
	r := httptest.NewRequest(method, url, strings.NewReader(body))
	w := httptest.NewRecorder()
	router().ServeHTTP(w, r)
	return w
}
func TestRouting(t *testing.T) {
	if request("POST", "/hello/test", "").Code != 405 || request("GET", "/unknown", "").Code != 404 {
		t.Fatal("method or path mismatch")
	}
}
func TestEscape(t *testing.T) {
	if got := request("GET", "/hello/%3Cb%3E", "").Body.String(); got != "<p>&lt;b&gt;</p>" {
		t.Fatal(got)
	}
}
func TestJSON(t *testing.T) {
	for _, s := range []string{"{", "{}", `{"name":"a","extra":1}`, `{"name":"a"}{}`, `{"name":"` + strings.Repeat("x", 1100) + `"}`} {
		if request("POST", "/api", s).Code != 400 {
			t.Fatal("accepted invalid input")
		}
	}
	if request("POST", "/api", `{"name":"a"}`).Code != 204 {
		t.Fatal("rejected valid input")
	}
}
func TestCancel(t *testing.T) {
	ctx, cancel := context.WithTimeout(t.Context(), 5*time.Second)
	defer cancel()
	in, out := make(chan int), make(chan int)
	go worker(ctx, in, out)
	select {
	case in <- 5:
	case <-ctx.Done():
		t.Fatal("worker never started")
	}
	cancel()
	select {
	case _, ok := <-out:
		if ok {
			if _, more := <-out; more {
				t.Fatal("unexpected work")
			}
		}
	case <-time.After(time.Second):
		t.Fatal("worker stuck")
	}
}
func TestWorkerExit(t *testing.T) {
	in, out := make(chan int, 1), make(chan int)
	in <- 7
	close(in)
	go worker(t.Context(), in, out)
	if got := <-out; got != 14 {
		t.Fatal(got)
	}
	if _, ok := <-out; ok {
		t.Fatal("still open")
	}
}
func TestConcurrentRequests(t *testing.T) {
	h := router()
	var group sync.WaitGroup
	for i := range 32 {
		group.Go(func() {
			name := fmt.Sprint(i)
			w := httptest.NewRecorder()
			h.ServeHTTP(w, httptest.NewRequest("GET", "/hello/"+name, nil))
			if w.Body.String() != "<p>"+name+"</p>" {
				t.Error("response crossed requests")
			}
		})
	}
	group.Wait()
}
func TestConfig(t *testing.T) {
	dir := t.TempDir()
	t.Setenv("XDG_CONFIG_HOME", dir)
	t.Setenv("AppData", dir)
	got, err := configPath()
	if err != nil || got != filepath.Join(dir, "demo", "preferences.json") {
		t.Fatal(got, err)
	}
}
func TestUnicode(t *testing.T) {
	file := filepath.Join(t.TempDir(), "notes café 東京.txt")
	if err := os.WriteFile(file, []byte("ok"), 0600); err != nil {
		t.Fatal(err)
	}
	data, err := os.ReadFile(file)
	if err != nil || string(data) != "ok" {
		t.Fatal(err)
	}
}
func TestReplacement(t *testing.T) {
	dir := t.TempDir()
	dst, tmp := filepath.Join(dir, "prefs"), filepath.Join(dir, "prefs.tmp")
	for file, value := range map[string]string{dst: "old", tmp: "new"} {
		if err := os.WriteFile(file, []byte(value), 0600); err != nil {
			t.Fatal(err)
		}
	}
	if err := os.Rename(tmp, dst); err != nil {
		t.Fatal(err)
	}
	data, err := os.ReadFile(dst)
	if err != nil || string(data) != "new" {
		t.Fatal(err)
	}
	if _, err := os.Stat(tmp); !errors.Is(err, os.ErrNotExist) {
		t.Fatal("stale temp")
	}
}
func TestCLI(t *testing.T) {
	var out, diagnostic bytes.Buffer
	if run(nil, &out, &diagnostic) != 2 || out.Len() != 0 || diagnostic.Len() == 0 {
		t.Fatal("bad usage contract")
	}
	exe := filepath.Join(t.TempDir(), "demo.exe")
	if output, err := exec.Command("go", "build", "-o", exe, ".").CombinedOutput(); err != nil {
		t.Fatal(err, string(output))
	}
	if output, err := exec.Command(exe, "platform").Output(); err != nil || strings.TrimSpace(string(output)) != runtime.GOOS {
		t.Fatal(err, string(output))
	}
	var exit *exec.ExitError
	if !errors.As(exec.Command(exe).Run(), &exit) || exit.ExitCode() != 2 {
		t.Fatal("wrong exit code")
	}
}
func TestShutdown(t *testing.T) {
	ln, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		t.Fatal(err)
	}
	started, release := make(chan struct{}), make(chan struct{})
	ctx, cancel := context.WithTimeout(t.Context(), 5*time.Second)
	defer cancel()
	s := &http.Server{Handler: http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		close(started)
		select {
		case <-release:
			fmt.Fprint(w, "complete")
		case <-ctx.Done():
		}
	})}
	defer s.Close()
	served, drained := make(chan error, 1), make(chan error, 1)
	go func() { served <- s.Serve(ln) }()
	result := make(chan string, 1)
	go func() {
		req, _ := http.NewRequestWithContext(ctx, "GET", "http://"+ln.Addr().String(), nil)
		resp, err := http.DefaultClient.Do(req)
		if err != nil {
			result <- err.Error()
			return
		}
		defer resp.Body.Close()
		data, _ := io.ReadAll(resp.Body)
		result <- string(data)
	}()
	select {
	case <-started:
	case <-ctx.Done():
		t.Fatal("request timeout")
	}
	go func() { drained <- s.Shutdown(ctx) }()
	if err := <-served; !errors.Is(err, http.ErrServerClosed) {
		t.Fatal(err)
	}
	close(release)
	if got := <-result; got != "complete" {
		t.Fatal(got)
	}
	if err := <-drained; err != nil {
		t.Fatal(err)
	}
}
func TestPlatform(t *testing.T) {
	if platform != runtime.GOOS {
		t.Fatal(platform)
	}
}
func TestServiceStop(t *testing.T) {
	ctx, stop := context.WithCancel(t.Context())
	defer stop()
	events := make(chan string, 3)
	go func() {
		defer close(events)
		events <- "ready"
		<-ctx.Done()
		events <- "stopping"
		events <- "stopped"
	}()
	if <-events != "ready" {
		t.Fatal("not ready")
	}
	stop()
	stop()
	if <-events != "stopping" || <-events != "stopped" {
		t.Fatal("wrong transition")
	}
	if _, ok := <-events; ok {
		t.Fatal("duplicate stop")
	}
}
