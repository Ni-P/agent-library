export async function mapBounded(items, limit, task, signal) {
  if (!Number.isSafeInteger(limit) || limit < 1) throw new RangeError('limit')
  signal?.throwIfAborted()
  const results = []
  let next = 0
  let failed = false
  let failure
  async function worker() {
    while (!failed && next < items.length) {
      try {
        signal?.throwIfAborted()
        const i = next++
        results[i] = await task(items[i], signal)
      } catch (error) {
        if (!failed) failure = error
        failed = true
      }
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, worker))
  if (failed) throw failure
  signal?.throwIfAborted()
  return results
}
