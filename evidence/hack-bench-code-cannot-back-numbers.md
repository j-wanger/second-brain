---
name: A hacking benchmark's public code could not produce its numbers
status: dropped
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one benchmark's public code, a file logger patched file opening in the parent, missing the child's reads, and a fallback injected a perfect-score patch when the model returned none, so its 50% natural-tampering rate may be the fallback.

## Sources
- notes/items/arxiv-org-abs-2603-11337.md: RewardHackingAgents code read by the note author, not run; the prompt also invited cheating and models were small

## History
- 2026-11-16 b17: created from RewardHackingAgents
- 2026-11-16 f-b17: dropped (verifier b17: code read, not run, so an inferred observation, not a finding); kept as a case-to-avoid Implementations line on check-the-scoring-instrument
