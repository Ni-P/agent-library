# Query comparison

1. Seed one parent, then 20 with distinct authors. Use the same page size and isolate fixture creation from measurement.
2. Count database calls through rendering. Compare repeated lookups by shape. A simple eager-loaded belongsTo should have stable query count for nonempty pages. Pagination can add a count query and polymorphic relations can add one per type.
3. Compare IDs, fields, ordering and access restrictions. Check memory if eager loading large child collections. For batch writes consider chunkById with a stable key and explicit grouping of OR conditions.
4. Record database engine, dataset, query counts and timing for each variant. Keep raw bindings private.
