# Dispatch and retry checks

```php
DB::transaction(function () use ($invoice) {
    $invoice->save();
    SendReceipt::dispatch($invoice->getKey())->afterCommit();
});
```

Assume a dispatchable job accepting an invoice ID. Test with a real outer commit in isolation. An enclosing test transaction can defer callbacks.

| Failure point | Expected evidence |
|---|---|
| Transaction rolls back | No dispatch |
| Worker retries before delivery | Eventual delivery uses the same durable key |
| Provider accepts and worker exits before recording success | Provider deduplicates the same operation or reconciliation checks delivery before resend |
| Two workers overlap | Atomic claim prevents competing writes and a stale claim can recover |

If a crash between database commit and publication would lose critical work, evaluate a transactional outbox with a retrying publisher.
