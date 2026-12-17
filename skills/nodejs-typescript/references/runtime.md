# Runtime decision

| Production entry | Inspect | Verify |
|---|---|---|
| Direct .ts | Exact Node minor, supported syntax, import extensions | Launch with production flags and run the project's type checker separately |
| Loader or bundler | Loader options, path aliases, output format | Build from clean sources and load the bundle without development aliases |
| Emitted JavaScript | tsconfig inheritance, module resolution and exports | Execute emitted entry and compile a tiny declaration consumer |

Native stripping does not implement tsconfig paths or check values at runtime. A type assertion on JSON leaves malformed data unchanged. Narrow external values before use.

```ts
function parseLimit(value: unknown): number {
  if (typeof value !== 'number' || !Number.isSafeInteger(value) || value < 1) {
    throw new TypeError('Expected a positive integer')
  }
  return value
}
```
