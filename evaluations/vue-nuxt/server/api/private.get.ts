// Synthetic test credential, never an application authentication scheme.
export default defineEventHandler(event => {
  const secret = useRuntimeConfig(event).fixtureSecret
  if (!secret || getHeader(event, 'authorization') !== 'Bearer ' + secret) {
    throw createError({ statusCode: 401, statusMessage: 'Unauthorized' })
  }
  return { allowed: true }
})
