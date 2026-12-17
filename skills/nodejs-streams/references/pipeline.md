# Transfer ownership

```js
import { pipeline } from 'node:stream/promises'
import { createReadStream, createWriteStream } from 'node:fs'

export async function copyToNewFile(source, target, signal) {
  await pipeline(createReadStream(source), createWriteStream(target, { flags: 'wx' }), { signal })
}
```

Use a new path in a caller-owned temporary directory. Publish it only after success and clean up that directory on failure. Never delete an existing destination after an exclusive-open error. Pipeline destroys participating streams on failure. If the destination is an HTTP response, plan error handling before sending headers.

Compare a slow sink with an uncontrolled loop that ignores the return value of write. Record peak queued bytes and a digest. Object mode counts objects, so cap individual object sizes separately.
