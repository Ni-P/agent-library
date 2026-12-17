// A unique value lets the browser test detect a second initial load.
export default defineEventHandler(event => ({
  id: String(getQuery(event).id),
  receipt: crypto.randomUUID()
}))
