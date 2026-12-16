# Python service

- Use [environment command] and [single-test command]. Tests use [fixture path] to isolate external calls.
- Public responses follow [schema path]. Check compatibility with [consumer test command] when fields or status codes change.
- Translate domain errors at [boundary path]. Preserve the public error shape illustrated in [test path].
- For retried writes, test duplicate delivery against the local fixture and check the number of persisted records.
