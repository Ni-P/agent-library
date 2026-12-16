---
name: ui-journey
description: "Exercise an existing web user journey in a browser and report functional and accessibility evidence. Use for UI verification. Exclude code-only review and API-only testing."
---

# Verify a browser journey

1. Identify a local or authorized test URL, disposable fixture and observable success condition. Use the existing browser harness.
2. Run the primary path from a clean state. Verify the resulting state after navigation or reload if persistence is expected.
3. Repeat with keyboard input and a narrow viewport. Check focus after dialogs close. Trigger a recoverable error with test data and verify the retry.
4. Prefer visible labels and state transitions over sleeps. On failure capture the first divergent step and relevant redacted console output.

Return a table of viewport, action, expected result and actual result. Distinguish blocked runs from passes. Avoid real transactions.
