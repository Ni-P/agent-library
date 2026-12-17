---
name: go-html-templates
description: "Render server-side Go HTML using html/template, layouts and contextual escaping. Skip plain-text templates."
---

# Render contextual HTML safely in Go

1. Identify trusted template sources, layouts, partial names and user-controlled data. Check concurrent rendering and shared state.
2. Use html/template and ordinary values for external text. Treat trusted HTML types as privileged. Parse before serving and buffer small pages if execution may fail.
3. Render harmless angle brackets, quotes and empty fields in each context. Inspect status and body on an execution error.

## Acceptance check

Text remains escaped and a failed render does not send a partial success. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/html/template) · Check the module version and target environment.
