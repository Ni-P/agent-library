---
name: nodejs-fastify
description: "Develop Fastify plugins, hooks, route schemas and injection tests. Skip generic HTTP client changes."
---

# Scope Fastify plugins and schemas

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Build the application separately from listen. Map registration order and plugin encapsulation. Check which decorators and hooks are inherited.
2. Use the installed major’s schema conventions. Define response schemas for sensitive payloads and validate before expensive lookups. Choose either callback or async completion for each hook.
3. Exercise valid and invalid requests with app.inject. Include a sibling plugin and serialize a fixture containing private fields. Close the app in teardown.

## Acceptance check

Use injection to prove the protected route and sibling route have the intended hooks and response fields. Record the result and any unverified conditions.

[Documentation](https://github.com/fastify/fastify/blob/main/docs/Guides/Testing.md) · Check the version used by this project.
