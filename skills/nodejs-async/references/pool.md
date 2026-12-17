# Bounded admission

This example accepts an array, preserves order and drains started work after the first rejection. Pass a signal to the operation so cancellation can interrupt I/O. Use a pull-based iterable for inputs too large to keep in memory.

See the [tested implementation](pool.mjs).

Avoid using Promise.race alone for timeouts. The losing operation can continue consuming resources after the caller stops waiting.
