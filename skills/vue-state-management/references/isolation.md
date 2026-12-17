# Check request isolation

1. Seed two unrelated synthetic identities with recognizable labels. Start both server renders and pause the first after the identity lookup.
2. Let the second request initialize, then resume both. Check HTML, serialized payloads and private cache entries separately.
3. For standalone Vue create a fresh app and store per request. In Nuxt use request-aware state, serialize only public data and reset account-specific state on logout.
4. Repeat with warm caches and a client account switch. Treat credentials as server-only values even when the client needs a display label.
