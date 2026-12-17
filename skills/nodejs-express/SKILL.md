---
name: nodejs-express
description: "Implement Express routing, middleware order and Express 4 or 5 error propagation. Skip other frameworks."
---

# Handle Express middleware and errors

Check the owning package, lockfile, runtime and nearby tests. Match the deployed versions and the project’s existing runner.

1. Inspect the installed major and any wrapper or patch. Trace router mounts, parser limits, authentication and the final error middleware.
2. Express 5 forwards rejected returned promises automatically. Express 4 requires an explicit path such as a compatible wrapper. Detached callbacks still need explicit error handling.
3. Keep the four-argument error middleware after routes. Delegate when headers were sent. Test a valid route, unmatched path, invalid body and a failure after output starts.

## Acceptance check

Exercise one thrown error and one rejected promise through the actual router. Check one response per request. Record the result and any unverified conditions.

[Documentation](https://expressjs.com/en/guide/error-handling.html) · Check the version used by this project.
