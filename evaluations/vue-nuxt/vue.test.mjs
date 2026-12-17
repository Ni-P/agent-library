import { test } from 'node:test'
import assert from 'node:assert/strict'
import { ref, watch, nextTick, onWatcherCleanup, computed, createSSRApp, h } from 'vue'
import { renderToString } from 'vue/server-renderer'

test('latest result wins even if a stale operation finishes last', async () => {
  const query = ref('old')
  const pending = new Map()
  const results = []
  const stop = watch(query, async key => {
    let current = true
    onWatcherCleanup(() => { current = false })
    await new Promise(resolve => pending.set(key, resolve))
    if (current) results.push(key)
  }, { immediate: true })
  try {
    query.value = 'new'
    await nextTick()
    pending.get('new')()
    await nextTick()
    pending.get('old')()
    await nextTick()
    assert.deepEqual(results, ['new'])
  } finally { stop() }
})

test('computed values cache and update on dependency changes', () => {
  const price = ref(5)
  const quantity = ref(2)
  let calls = 0
  const total = computed(() => { calls++; return price.value * quantity.value })
  assert.equal(total.value, 10)
  assert.equal(total.value, 10)
  assert.equal(calls, 1)
  quantity.value = 0
  assert.equal(total.value, 0)
  price.value = 7
  quantity.value = 3
  assert.equal(total.value, 21)
})

test('concurrent SSR requests have independent state', async () => {
  function page(name) {
    const user = ref('')
    return renderToString(createSSRApp({
      async setup() {
        user.value = name
        await Promise.resolve()
        return () => h('p', user.value)
      }
    }))
  }
  assert.deepEqual(await Promise.all(['A','B'].map(page)), ['<p>A</p>', '<p>B</p>'])
})
