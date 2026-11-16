---
name: Fix a flaky test by waiting on produced state, with an injected clock
kind: technique
attached_to:
  - {to: time-bound-measures-the-platform, as: technique}
---
To fix a flaky test, reproduce the original shard order, repair the producer, inject clocks instead of sleeps, and wait on the state the action produces, never on the action's return.

## Sources
- notes/items/docs-openclaw-ai-help-testing-writing-tests.md: OpenClaw's flake triage on its test-writing page and proof policy
- notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md: poll a ready-state predicate instead of asserting after a fixed time; also reset shared global state between tests

## History
- 2026-11-16 b35: created from OpenClaw's test-writing guide
- 2026-11-16 b35: Sources line added from Spotify's flaky-test post
