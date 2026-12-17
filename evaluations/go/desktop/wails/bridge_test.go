package bridge

import (
	"context"
	"encoding/json"
	"github.com/wailsapp/wails/v3/pkg/application"
	"testing"
)

type Preview struct{}

func (*Preview) Label(s string) string { return "Preview: " + s }
func (*Preview) private()              {}

func TestBinding(t *testing.T) {
	application.New(application.Options{})
	b := application.NewBindings(nil, nil)
	if err := b.Add(application.NewService(&Preview{})); err != nil {
		t.Fatal(err)
	}
	const prefix = "example.com/agent-library/wails-checks.Preview."
	lookup := func(name string) *application.BoundMethod {
		return b.Get(&application.CallOptions{MethodName: prefix + name})
	}
	if lookup("private") != nil {
		t.Fatal("exposed private method")
	}
	method := lookup("Label")
	if method == nil {
		t.Fatal("missing method")
	}
	got, err := method.Call(context.Background(), []json.RawMessage{json.RawMessage(`"demo"`)})
	if err != nil || got != "Preview: demo" {
		t.Fatalf("got %v, %v", got, err)
	}
	if _, err := method.Call(context.Background(), nil); err == nil {
		t.Fatal("accepted missing argument")
	}
}
