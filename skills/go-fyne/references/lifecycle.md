# Desktop verification matrix

| Layer | Reproduction | Expected evidence |
|---|---|---|
| Logic | Cancel midway through a temporary export | Worker exits, partial data cleaned up and previous file retained |
| Fyne | Use a virtual window with test.Type and test.Tap | Disabled actions ignore taps, validation enables one save |
| Wails | Register an explicit service and call an exported method with a bad argument | Invalid call rejected, internal helpers unavailable |
| Linux | Start the installed launcher as a desktop user from a different directory | Assets load, keyboard focus works and optional desktop services can be absent |
| Windows | Launch from Explorer under a standard account and change monitor scale | Labels stay readable, WebView2 availability is handled when required |
| Both | Close during work, reopen, cancel and retry, then exit | No stale progress, duplicate callback or orphan worker |

Record toolkit version, display session, package format and build flags. A virtual window or server-tagged bridge test cannot establish OS integration. Use a disposable user profile for installation and recovery trials.
