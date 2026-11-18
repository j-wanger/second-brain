---
name: A reminded model truncated an irrelevant tool output in every trial
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
With a 20k-token irrelevant tool output in a seeded 57k-token context and the size reminder firing, claude-sonnet-4-6 truncated it in 100/100 trials (Wilson 96.3-100%); 89 cut only that output.

## Sources
- sources/repos/kenneth-ge__opencode-context-engineering.md: one synthetic conversation; the test's AGENTS.md steers toward selective truncation; measures targeting only, not task quality

## History
- 2026-11-18 b135: created from the opencode-context-engineering repo study
