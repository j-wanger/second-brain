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
- notes/items/arxiv-org-abs-2207-01047.md: async and concurrency fixes wait for an event, add await or a lock, or raise a timeout; the fix label includes fixes that add time
- notes/items/arxiv-org-abs-2402-09745.md: insert a wait on the properties last changed in the command's recorded end state; where no target is known, wait for a quiet period with no change for a window (the note's inference)

## History
- 2026-11-16 b35: created from OpenClaw's test-writing guide
- 2026-11-16 b35: Sources line added from Spotify's flaky-test post
- 2026-11-16 b41: Sources line from the JavaScript flaky-test study
- 2026-11-16 f-b41: JavaScript flaky-test study Sources line corrected (verifier b41, log 5604): the paper's fix patterns include raising a timeout
- 2026-11-17 b78: Sources line from WEFix
