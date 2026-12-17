import test, { before, after } from 'node:test'
import assert from 'node:assert/strict'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import { randomUUID } from 'node:crypto'
import { setTimeout as sleep } from 'node:timers/promises'
import { chromium } from 'playwright-core'

const secret = randomUUID()
const port = process.env.FIXTURE_PORT || '39175'
const base = 'http://127.0.0.1:' + port
let server, browser, html
before(async () => {
  server = spawn(process.execPath, ['.output/server/index.mjs'], {
    env: { ...process.env, NITRO_HOST: '127.0.0.1', NITRO_PORT: port, NUXT_FIXTURE_SECRET: secret },
    stdio: 'inherit'
  })
  for (let n = 0; n < 100; n++) {
    if (server.exitCode !== null) throw new Error('Production server exited')
    const response = await fetch(base + '/first', { signal: AbortSignal.timeout(5000) }).catch(() => null)
    if (response) {
      html = await response.text()
      break
    }
    await sleep(100)
  }
  assert.ok(html, 'Missing production response')
  browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || '/usr/bin/chromium' })
})
after(async () => {
  try { await browser?.close() } finally {
    if (server && server.exitCode === null && !server.signalCode) {
      const exited = once(server, 'exit')
      const timer = setTimeout(() => server.kill('SIGKILL'), 3000)
      server.kill()
      await exited
      clearTimeout(timer)
    }
  }
})

async function visit(t) {
  const page = await browser.newPage()
  t.after(() => page.close())
  page.setDefaultTimeout(7000)
  const errors = []
  const requests = []
  page.on('pageerror', err => errors.push(err.message))
  page.on('console', msg => {
    if (/hydration|mismatch/i.test(msg.text())) errors.push(msg.text())
  })
  page.on('request', req => {
    if (new URL(req.url()).pathname === '/api/item') requests.push(req.url())
  })
  const response = await page.goto(base + '/first')
  await page.locator('main[data-ready=true]').waitFor()
  return { page, errors, requests, source: await response.text() }
}

test('production build serves server-rendered content', () => {
  assert.match(html, /<h1>Item first<\/h1>/)
})
test('metadata exists before JavaScript executes', () => {
  assert.match(html, /<title>Item first<\/title>/)
  assert.match(html, /<meta [^>]*name="description"[^>]*content="Details for first"/)
})
test('runtime configuration exposes only the public label', () => {
  assert.ok(html.includes('visible-label'))
  assert.ok(!html.includes(secret))
})
test('direct API requests require authorization', async () => {
  for (const [token, expected] of [['', 401], ['wrong', 401], [secret, 200]]) {
    const response = await fetch(base + '/api/private', {
      headers: token ? { authorization: 'Bearer ' + token } : {}
    })
    assert.equal(response.status, expected)
    const body = await response.text()
    assert.ok(!body.includes(secret))
    if (expected === 200) assert.deepEqual(JSON.parse(body), { allowed: true })
  }
})
test('initial hydration preserves rendered content', async t => {
  const { page, errors, source } = await visit(t)
  assert.match(source, /<h1>Item first<\/h1>/)
  assert.equal(await page.locator('h1').innerText(), 'Item first')
  assert.deepEqual(errors, [])
})
test('hydration reuses the SSR receipt without a browser refetch', async t => {
  const { page, requests, source } = await visit(t)
  const receipt = source.match(/id="receipt">([a-f0-9-]{36})</)?.[1]
  assert.ok(receipt)
  assert.equal(await page.locator('#receipt').innerText(), receipt)
  assert.deepEqual(requests, [])
})
test('component emits update the parent and flow back through props', async t => {
  const { page } = await visit(t)
  await page.click('#plus')
  assert.equal(await page.locator('output').innerText(), '1')
  assert.equal(await page.locator('#plus').innerText(), 'Count 1')
})
test('unmounted child releases its event listener', async t => {
  const { page } = await visit(t)
  const step = () => page.evaluate(() => {
    let calls = 0
    const observed = () => { calls++ }
    window.addEventListener('fixture-observed', observed)
    window.dispatchEvent(new Event('fixture-step'))
    window.removeEventListener('fixture-observed', observed)
    return calls
  })
  assert.equal(await step(), 1)
  assert.equal(await page.locator('output').innerText(), '1')
  await page.click('#toggle')
  await page.locator('#plus').waitFor({ state: 'detached' })
  assert.equal(await step(), 0)
  await page.click('#toggle')
  assert.equal(await step(), 1)
  assert.equal(await page.locator('output').innerText(), '2')
})
test('client navigation updates route data and metadata', async t => {
  const { page, errors } = await visit(t)
  await page.evaluate(() => { window.fixtureMarker = true })
  await page.getByText('Next item').click()
  await page.getByRole('heading', { name: 'Item second' }).waitFor()
  await page.waitForFunction(() => document.title === 'Item second')
  assert.equal(await page.evaluate(() => window.fixtureMarker), true)
  assert.deepEqual(errors, [])
})
