# Reject stale watcher results

Vue 3.5+ allows onWatcherCleanup during synchronous watcher execution. For older Vue 3 projects use the cleanup callback supplied to watch. Register it before awaiting. Invalidate results even if the client ignores cancellation.

```ts
watch(query, async (value, previous, onCleanup) => {
  const controller = new AbortController()
  let current = true
  onCleanup(() => {
    current = false
    controller.abort()
  })
  try {
    const data = await search(value, controller.signal)
    if (current) results.value = data
  } catch (error) {
    if (current) reportError(error)
  }
})
```

Supply the application's search and reporting functions. Resolve request two before request one, then unmount during a third. Check both the visible results and the error path.
