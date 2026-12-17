---
name: laravel-sanctum
description: "Configure or debug Laravel Sanctum SPA cookies or personal access tokens. Exclude generic authorization-only tasks."
---

# Verify Sanctum authentication

Check composer.lock, the nearest implementation and its tests first. Match installed versions and use the project’s command runner.

1. Identify cookie-based first-party authentication versus bearer tokens. Check middleware registration and guard selection against the installed Laravel version.
2. For SPAs verify stateful hosts including ports, cookie domain, credentialed requests and the CSRF initialization sequence. Preserve CSRF protection. For tokens, scope abilities and check revocation.
3. Apply object policies even when an ability passes. Avoid exposing token values. Include a real HTTP flow because mocked authentication can hide cookie or middleware errors.

## Acceptance check

Verify authenticated, anonymous and expired or revoked sessions or tokens through the actual guard. Report the evidence and any unverified paths.

[Reference](https://laravel.com/php/docs/13.x/sanctum) · Select the version used by this project.
