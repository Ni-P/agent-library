---
name: test-generation
description: "Add focused automated tests for existing behavior or coverage gaps. Exclude fixes that require production changes and exploratory browser journeys."
---

# Test Generation

1. Identify the contract and check adjacent tests for conventions. Map missing branches to concrete inputs, expected outputs and the defect each case would detect.
2. Use the smallest layer that observes the behavior. Control time, external calls and randomness. Avoid assertions on private implementation details.
3. Run tests individually and together. Where practical, verify that a temporary fault in an isolated copy fails the relevant assertion.
4. Report coverage by behavior, remaining gaps and any apparent defects. Preserve production code for a test-only request.
