---
name: nodejs-nestjs
description: "Change NestJS modules, providers, guards, pipes or framework tests. Skip framework-neutral business logic."
---

# Wire NestJS features and tests

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Check installed Nest integrations and any official Nest skills. Trace module imports, exports, provider tokens, global guards and application bootstrap.
2. Register providers in their owning module. Verify scope before sharing request state. Keep DTO validation and authorization separate. Preserve metadata used by decorators.
3. Override only external dependencies in the testing module. Mirror global bootstrap settings in end-to-end tests, initialize the application and close it after assertions.

## Acceptance check

Resolve the module in a testing container and exercise authorized and denied requests with production-like global pipes. Record the result and any unverified conditions.

[Documentation](https://docs.nestjs.com/fundamentals/testing) · Check the version used by this project.
