# Nuxt application guidance

## Discover the project

- Inspect the installed Nuxt, Vue, Nitro and module versions. Read nuxt.config, workspace scripts, layers, srcDir, aliases, rendering rules and deployment preset.
- Follow existing app and server locations and auto-import conventions. Regenerate generated types through the project tooling. Leave .nuxt and .output untouched by hand.

## Request lifecycle

- For universal page reads prefer useFetch or useAsyncData with stable keys and consistent options. Include relevant route state. Keep user mutations separate and prevent duplicate work during hydration.
- Keep first render deterministic across server and browser. Isolate browser APIs and fix hydration warnings at their source. Keep request-specific mutable state out of shared modules.
- Validate and authorize protected operations inside server handlers. Route middleware guides navigation. Verify direct requests independently.
- Keep secrets out of public runtime config, serialized state, errors and logs. Apply shared caching only to responses verified safe across identities.
- Set meaningful titles, canonical URLs and status codes. Confirm prerendered paths, image delivery and dynamic endpoints work on the chosen host.

## Verification

- Check initial HTML, hydration, client navigation, back navigation and missing routes. Compare server activity with browser requests.
- Test two identities, failure and retry where relevant. Check the configured type checker, runtime tests and production output. Report adapter-specific gaps and unverified assumptions.
