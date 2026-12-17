package main

import (
	"context"
	"encoding/json"
	"fmt"
	"html/template"
	"io"
	"net/http"
	"os"
	"path/filepath"
)

func configPath() (string, error) {
	dir, err := os.UserConfigDir()
	if err != nil {
		return "", err
	}
	return filepath.Join(dir, "demo", "preferences.json"), nil
}

func router() http.Handler {
	mux := http.NewServeMux()
	page := template.Must(template.New("page").Parse("<p>{{.}}</p>"))
	mux.HandleFunc("GET /hello/{name}", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "text/html; charset=utf-8")
		if err := page.Execute(w, r.PathValue("name")); err != nil {
			return
		}
	})
	mux.HandleFunc("POST /api", func(w http.ResponseWriter, r *http.Request) {
		var body struct {
			Name string `json:"name"`
		}
		dec := json.NewDecoder(http.MaxBytesReader(w, r.Body, 1024))
		dec.DisallowUnknownFields()
		if dec.Decode(&body) != nil || body.Name == "" || dec.Decode(new(any)) != io.EOF {
			http.Error(w, "invalid request", 400)
			return
		}
		w.WriteHeader(204)
	})
	return mux
}

func worker(ctx context.Context, in <-chan int, out chan<- int) {
	defer close(out)
	for {
		select {
		case <-ctx.Done():
			return
		case value, ok := <-in:
			if !ok {
				return
			}
			select {
			case out <- value * 2:
			case <-ctx.Done():
				return
			}
		}
	}
}

func run(args []string, out, diagnostic io.Writer) int {
	if len(args) != 1 || args[0] != "platform" {
		fmt.Fprintln(diagnostic, "usage: demo platform")
		return 2
	}
	fmt.Fprintln(out, platform)
	return 0
}
func main() { os.Exit(run(os.Args[1:], os.Stdout, os.Stderr)) }
