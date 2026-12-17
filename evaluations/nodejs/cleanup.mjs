import { createServer } from 'node:net'
import { once } from 'node:events'
import assert from 'node:assert/strict'

async function run() {
  const timer = setInterval(() => {}, 60000)
  const server = createServer()
  try {
    server.listen(0, '127.0.0.1')
    await once(server, 'listening')
    throw new Error('injected')
  } finally {
    clearInterval(timer)
    const closed = once(server, 'close')
    server.close()
    await closed
  }
}

await assert.rejects(run, /injected/)
console.log('closed')
