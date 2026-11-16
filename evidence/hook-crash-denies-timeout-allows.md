---
name: A crashing check hook denied, a timed-out one allowed
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
An agent CLI turns any hook exit other than 0 or 1 with plain text into a deny, so a crash's error text becomes the model's next prompt; a timed-out hook is dropped and the turn allowed, failing open.

## Sources
- notes/items/geminicli-com-docs-hooks-reference.md: hookRunner.ts and hookAggregator.ts, default timeout 60 s; inferred from the code, not run

## History
- 2026-11-16 b13: created from the Gemini CLI hooks reference
