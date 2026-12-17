import test from 'node:test'
import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { Readable, Writable } from 'node:stream'
import { finished, pipeline } from 'node:stream/promises'
import { setImmediate as tick, setTimeout as sleep } from 'node:timers/promises'
import { createServer, get } from 'node:http'
import { once } from 'node:events'
import { spawnSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'
import { mkdtemp, writeFile, rm } from 'node:fs/promises'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { mapBounded } from '../../skills/nodejs-async/references/pool.mjs'

function * chunks() {
  for (let i = 0; i < 256; i++) yield Buffer.alloc(1024, i)
}

async function transfer(controlled) {
  const hash = createHash('sha256')
  let peak = 0
  class SlowSink extends Writable {
    write(...args) {
      const ready = super.write(...args)
      peak = Math.max(peak, this.writableLength)
      return ready
    }

    _write(chunk, encoding, done) {
      hash.update(chunk)
      setImmediate(done)
    }
  }
  const sink = new SlowSink({ highWaterMark: 4096 })
  if (controlled) {
    await pipeline(Readable.from(chunks()), sink)
  } else {
    // Deliberate regression for comparison.
    for (const chunk of chunks()) sink.write(chunk)
    sink.end()
    await finished(sink)
  }
  return { peak, digest: hash.digest('hex') }
}

test('backpressure bounds the queue without changing bytes', async t => {
  const baseline = await transfer(false)
  const fixed = await transfer(true)
  t.diagnostic('queued bytes: ' + baseline.peak + ' -> ' + fixed.peak)
  assert.equal(fixed.digest, baseline.digest)
  assert.equal(baseline.peak, 256 * 1024)
  assert.ok(fixed.peak > 0 && fixed.peak <= 4096)
})

test('pool bounds active work and preserves order', async () => {
  let active = 0
  let peak = 0
  const result = await mapBounded([3, 1, 2, 0], 2, async n => {
    peak = Math.max(peak, ++active)
    for (let i = 0; i < n; i++) await tick()
    active--
    return n * 2
  })
  assert.equal(peak, 2)
  assert.equal(active, 0)
  assert.deepEqual(result, [6, 2, 4, 0])
  await assert.rejects(mapBounded([], 0, tick), RangeError)
})

test('deadline aborts in-flight work and stops admission', async () => {
  const started = []
  const stopped = []
  const timeout = AbortSignal.timeout(20)
  await assert.rejects(mapBounded([1, 2, 3], 2, async (id, signal) => {
    started.push(id)
    try { await sleep(2000, undefined, { signal }) }
    finally { stopped.push(id) }
  }, timeout), { name: 'AbortError' })
  assert.deepEqual(started, [1, 2])
  assert.deepEqual(stopped.sort(), [1, 2])
})

test('resource cleanup permits natural exit after failure', () => {
  const file = fileURLToPath(new URL('./cleanup.mjs', import.meta.url))
  const child = spawnSync(process.execPath, [file], { timeout: 5000, encoding: 'utf8' })
  assert.ifError(child.error)
  assert.equal(child.status, 0, child.stderr)
  assert.equal(child.stdout.trim(), 'closed')
})

test('ESM and CommonJS consumers resolve conditional exports', async t => {
  const dir = await mkdtemp(join(tmpdir(), 'entry-'))
  t.after(() => rm(dir, { recursive: true, force: true }))
  const pkg = { name: 'test-entry', type: 'module',
    exports: { '.': { import: './esm.js', require: './cjs.cjs' } } }
  await writeFile(join(dir, 'package.json'), JSON.stringify(pkg))
  await writeFile(join(dir, 'esm.js'), 'export const value = 42')
  await writeFile(join(dir, 'cjs.cjs'), 'exports.value = 42')
  for (const [mode, expression] of [
    ['module', "import {value} from 'test-entry'; console.log(value)"],
    ['commonjs', "console.log(require('test-entry').value)"]
  ]) {
    const run = spawnSync(process.execPath, ['--input-type='+mode, '-e', expression],
      { cwd: dir, timeout: 5000, encoding: 'utf8' })
    assert.equal(run.status, 0, run.stderr)
    assert.equal(run.stdout.trim(), '42')
  }
})

test('pool forwards the first failure after draining siblings', async () => {
  const cause = new Error('injected')
  const events = []
  await assert.rejects(mapBounded([1, 2, 3], 2, async id => {
    events.push(id)
    if (id === 1) throw cause
    await tick()
    events.push('drained')
    throw new Error('later failure')
  }), error => error === cause)
  assert.deepEqual(events, [1, 2, 'drained'])
})

function request(port) {
  return new Promise((resolve, reject) => {
    get({ host: '127.0.0.1', port, agent: false }, res => {
      let body = ''
      res.on('data', chunk => { body += chunk })
      res.on('end', () => resolve(body))
      res.on('error', reject)
    }).on('error', reject)
  })
}

test('HTTP shutdown refuses new connections and drains the current one',
  { timeout: 5000 }, async t => {
    const server = createServer()
    t.after(() => {
      server.close()
      server.closeAllConnections()
    })
    server.listen(0, '127.0.0.1')
    await once(server, 'listening')
    const { port } = server.address()
    const received = once(server, 'request')
    const first = request(port)
    const [, response] = await received
    const closed = once(server, 'close')
    server.close()
    assert.equal(server.listening, false)
    await assert.rejects(request(port), { code: 'ECONNREFUSED' })
    response.end('complete')
    assert.equal(await first, 'complete')
    await closed
  })
