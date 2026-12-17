---
name: go-observability
description: "Instrument Go services with structured logging, metrics and distributed traces across request boundaries."
---

# Instrument Go requests and jobs

1. Identify the logger, trace exporter and current propagation boundaries. Decide which measurements explain the reported failure.
2. Carry context into downstream calls. Use structured attributes, route patterns and bounded metric labels. Exclude credentials and raw payloads.
3. Capture two interleaved operations and one failure locally. Verify spans end and exporter shutdown is bounded.

## Acceptance check

Events correlate to the correct request without leaking identity data. Report the observed result and remaining gaps.

[Reference](https://opentelemetry.io/docs/languages/go/) · Check the module version and target environment.
