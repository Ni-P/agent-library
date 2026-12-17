# Vue and Nuxt regression suite

The fixture uses Vue 3.5.47 and Nuxt 4.7.1 with Node 24. From this directory use a local Chrome or Chromium installation. The default executable is /usr/bin/chromium. Set CHROME_BIN for other locations. Set FIXTURE_PORT if loopback port 39175 is occupied.

```sh
npm ci --ignore-scripts --no-audit --no-fund
npm run build
npm test
```

The tests launch a temporary server on loopback and a headless browser. The fake credential is generated per run. Do not reuse the demonstration endpoint for real authentication.

| Scenario | What the check observes |
|---|---|
| Watcher invalidation | A slow, obsolete result cannot replace the latest result |
| Computed updates | Cached reads, zero and changed dependencies |
| SSR isolation | Two overlapping renders retain distinct identities |
| Component cleanup | A global listener fires once before removal, never while detached and once after remount |
| Props and events | One click changes parent state and the child label |
| Hydration | Matching initial heading, mounted state and no detected mismatch errors |
| Initial fetch | Server receipt preserved with zero client requests to the item endpoint during initial hydration |
| Route changes | New record and title without document replacement |
| Runtime config | Public label present and server marker absent from HTML |
| Authorization | Missing and wrong tokens rejected, correct synthetic token accepted |
| SEO | Title and description in raw HTML |
| Production output | Built server starts and renders the page |

## Agent trial

In a disposable copy remove the watcher's invalidation guard, or remove the listener cleanup in Counter.vue. Confirm the corresponding check fails. For component changes rebuild before running tests. Give the agent only the broken source and a symptom, keeping the verifier separate. Compare unguided, template-only, skill-only and combined runs. Track observed selection and results in [results.csv](../results.csv).

The browser check measures client refetches. It cannot count internal server queries. The suite does not measure production traffic or certify third-party modules or hosting platforms.
