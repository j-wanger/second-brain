---
name: Escalate to a stronger model when the newest tool call keeps repeating or failing
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Escalate an agent to a stronger model when its newest tool call repeats, or errors, at least 3 times in the last 6 calls. Anchoring on the newest call avoids escalating a task that recovered; it needs no model call.

## Sources
- sources/repos/BerriAI__litellm.md: complexity_router/stall_detector.py; window and threshold are example config values

## History
- 2026-11-17 b89: created from the litellm repo note
