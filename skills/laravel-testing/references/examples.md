# Equivalent guest checks

Assume a protected JSON route returning 401 for guests. Adapt the URL and status to the application. Use one test style per existing suite.

Pest with the framework test case configured for this directory

```php
it('requires authentication', function () {
    $this->getJson('/api/invoices')->assertUnauthorized();
});
```

PHPUnit method inside a class extending Tests\\TestCase

```php
public function test_guest_cannot_list_invoices(): void
{
    $this->getJson('/api/invoices')->assertUnauthorized();
}
```

Add an authenticated actor from a second account. Verify a known private record is absent or forbidden. A successful response alone cannot establish isolation.
