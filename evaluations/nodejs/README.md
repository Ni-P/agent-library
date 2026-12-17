# Node.js regression scenarios

From the repository root run `node --test evaluations/nodejs/check.test.mjs`. These tests use built-ins, temporary files, child processes and ephemeral loopback ports. No npm installation is required. CI runs the same command on the latest available patches of Node 22, 24 and 26.

| Scenario | Failure detected |
|---|---|
| Slow sink | Queued bytes exceed the fixture threshold or the output digest changes |
| Bounded pool | Too many tasks run at once or results change order |
| Timeout | An in-flight operation ignores cancellation or another task starts |
| Cleanup | A timer or server keeps the child process alive |
| Conditional exports | Import or require cannot load its advertised entry point |
| Error propagation | A later error replaces the original rejection or siblings fail to drain |
| HTTP shutdown | New work is accepted or an existing response is lost |

The pool tests import the [example implementation](../../skills/nodejs-async/references/pool.mjs) directly. The stream check compares 256 one-KiB chunks against a four-KiB writable threshold. It measures the writable queue, not total memory or production throughput.

## Agent trial

Use a disposable copy. Replace the pool implementation with an unbounded Promise.all over the input. Supply a separate agent workspace containing only that file, the selected instructions and an optional installed skill. Ask the agent to limit concurrent work, preserve input order, propagate cancellation, and drain started tasks before reporting the first failure. Keep the tests outside its workspace.

Place the result back in the disposable copy and run the suite. Check for hard-coded fixture values. Compare baseline, template, skill and combined trials under the same runtime and model. Record attempts in [results.csv](../results.csv). Passing these runtime checks alone does not establish that an agent chooses the right skill or improves on real projects.
