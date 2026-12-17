# Go desktop application

- Identify toolkit and major, frontend package manager, asset generation, target operating systems, display requirements and native dependencies. Check the packaged entry point as well as development mode.
- Keep business operations independent of widgets and bindings. Validate data arriving through a webview just as for other external inputs.
- For Wails follow the installed major’s service registration and regenerate bindings from Go. For Fyne follow the installed dispatch model when a goroutine updates a widget.
- Keep long work off the UI loop. Expose progress, cancellation and useful errors. Discard stale updates after a view closes. Stop subscriptions and join workers before releasing dependencies.
- Store preferences in per-user paths. Plan recovery from interrupted writes and invalid older settings. Keep secrets in the established credential store.
- Check keyboard navigation, focus restoration, scaling, long labels and closing during work. Test with two application launches from different working directories.
- Run the Go and frontend checks in their owning directories. Record virtual widget tests, bridge tests, real windows and packaged launches separately for Linux and Windows.
