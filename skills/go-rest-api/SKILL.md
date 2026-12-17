---
name: go-rest-api
description: "Implement Go JSON endpoints, validation, pagination and HTTP response compatibility. Exclude HTML-only pages."
---

# Maintain Go JSON API contracts

1. Record methods, status codes, wire names, null behavior, error shape and existing consumer expectations.
2. Bound request bodies before decoding. Validate a single complete JSON value and apply the documented unknown-field policy. Scope queries before pagination.
3. Test malformed, oversized and trailing input, denied records, tied sort keys and empty pages. Verify headers before the first write.

## Acceptance check

Old clients can decode success and error responses without extra private fields. Report the observed result and remaining gaps.

[Reference](https://pkg.go.dev/encoding/json) · Check the module version and target environment.
