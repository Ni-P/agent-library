---
name: architecture-review
description: "Assess system boundaries, failure modes and design trade-offs in an existing architecture. Exclude line-by-line patch review and vendor research."
---

# Architecture Review

1. Trace one request through its components, durable writes and external dependencies. Cite files or diagrams for each boundary and mark missing evidence.
2. Walk through a timeout after commit, a duplicate message and a partial outage where applicable. Identify who retries and who owns correctness.
3. Rank risks by plausible user impact and evidence. Compare keeping the design with the smallest change that addresses the highest risk.
4. Return a concise decision record with constraints, trade-offs, migration cost and one experiment that could change the recommendation.
