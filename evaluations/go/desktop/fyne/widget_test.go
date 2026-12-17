package desktop

import (
	"fyne.io/fyne/v2/container"
	"fyne.io/fyne/v2/test"
	"fyne.io/fyne/v2/widget"
	"testing"
)

func TestSave(t *testing.T) {
	app := test.NewApp()
	defer app.Quit()
	field := widget.NewEntry()
	status := widget.NewLabel("No changes")
	save := widget.NewButton("Save", func() { status.SetText("Saved " + field.Text) })
	field.OnChanged = func(s string) {
		if s == "" {
			save.Disable()
		} else {
			save.Enable()
		}
	}
	save.Disable()
	window := test.NewWindow(container.NewVBox(field, save, status))
	defer window.Close()
	test.Tap(save)
	if status.Text != "No changes" {
		t.Fatal(status.Text)
	}
	test.Type(field, "demo")
	test.Tap(save)
	if status.Text != "Saved demo" {
		t.Fatal(status.Text)
	}
}
