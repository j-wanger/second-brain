---
name: Carry each failed attempt's exit code and output into the next try
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Keep each failed attempt as a handle with its exit code, stdout and stderr, and show that history to the next attempt, within a small try budget (default 3).

## Sources
- notes/items/gh-autocoderoversg-auto-code-rover.md: reproducer attempts in TestAgent kept as non-reproducing handles

## History
- 2026-11-16 b53: created from the AutoCodeRover repo
