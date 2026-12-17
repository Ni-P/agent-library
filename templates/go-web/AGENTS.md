# Go web application

- Inspect go.mod, router registration, middleware order, reverse proxy trust, request limits and existing client fixtures. Check the actual framework major before choosing handler or binding APIs.
- Trace the route from authentication through authorization and storage to its serialized response. Keep business behavior callable outside HTTP.
- Bound request bodies and validate content before side effects. Preserve documented status, headers, pagination and error shape. Never expose raw internal errors.
- Use html/template for user-facing HTML. Treat raw trusted types as privileged. For fragment responses check full-page fallback and cache variation.
- Use parameterized operations, transaction-scoped writes and request contexts. Close rows and outbound response bodies. Keep credentials out of logs.
- Set timeouts appropriate to ordinary and streaming routes. Stop admission before draining with a new deadline. Explicitly supervise upgraded connections.
- Run gofmt, go vet and targeted tests with the actual router. Include denied access, malformed bodies, HTML escaping, cancellation, failure after partial output and graceful shutdown. Verify loopback behavior where recorders are insufficient.
