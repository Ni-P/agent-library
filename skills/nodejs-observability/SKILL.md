---
name: nodejs-observability
description: "Instrument Node.js with structured logs, metrics and OpenTelemetry context. Skip unrelated formatting or dashboards."
---

# Trace Node.js requests across async work

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Locate logger, instrumentation bootstrap and exporter. Verify initialization order relative to instrumented modules and existing automatic spans.
2. Propagate context through asynchronous boundaries. Use a request-local store when needed. Use route templates for labels and redact tokens and user payloads before export.
3. Capture synthetic spans locally. Verify spans end on exceptions, shutdown flush is bounded and exporter failures do not break request handling.

## Acceptance check

Trace two interleaved requests and a failure. Confirm no cross-request IDs, secrets or unbounded metric labels. Record the result and any unverified conditions.

[Documentation](https://opentelemetry.io/docs/languages/js/getting-started/nodejs/) · Check the version used by this project.
