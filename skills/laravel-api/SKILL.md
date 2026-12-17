---
name: laravel-api
description: "Implement Laravel JSON endpoints, Form Requests, API Resources and pagination. Skip HTML flows and token setup."
---

# Maintain Laravel API contracts

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Read a neighboring endpoint and consumer fixture. Record route version, guard, envelope, null semantics, status codes and pagination contract.
2. Apply visibility scopes before filtering and pagination. Allowlist sort fields, cap page size and include a deterministic tie breaker. Use an existing Form Request pattern for validation and authorization.
3. Use an explicit resource field list. Include optional relationships through whenLoaded and eager load only authorized expansions. Preserve existing links and meta fields.
4. Test with a JSON Accept header. Compare empty, first and subsequent pages, invalid filters, a denied request and a pre-change consumer fixture.

## Acceptance check

Check item shape, page metadata, authorization and JSON validation failures against client expectations. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/eloquent-resources) · Select the version used by this project.
