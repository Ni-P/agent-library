# Per-user settings

```go
func configPath() (string, error) {
    base, err := os.UserConfigDir()
    if err != nil {
        return "", fmt.Errorf("resolve user config: %w", err)
    }
    return filepath.Join(base, "demo", "settings.json"), nil
}
```

This resolves a path only. Test with XDG_CONFIG_HOME on Linux and AppData on Windows in a temporary environment. Choose a service-owned path separately for background services. Keep cache, durable data and credentials separate from preferences.
