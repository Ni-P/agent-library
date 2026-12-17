# Verify shutdown

Start the server on a loopback listener with a handler blocked by a test channel. Wait for handler entry before initiating shutdown. Do not reuse the already-cancelled signal context.

```go
func drain(s *http.Server, budget time.Duration) error {
    ctx, cancel := context.WithTimeout(context.Background(), budget)
    defer cancel()
    return s.Shutdown(ctx)
}
```

Wait for Serve to return http.ErrServerClosed, release the handler and assert that the client reads the complete response. Join the drain operation before process exit. Exercise timeout separately and decide when to force close. Track upgraded sockets independently.
