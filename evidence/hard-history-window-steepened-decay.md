---
name: Keeping only the last output steepened horizon decay
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
Sending only the system prompt, the agent's last output and the new instruction steepened decay: logit slope per doubling -0.69 against -0.44 with full history (p=3e-6); all instructions in one prompt gave -0.40 (p=0.51).

## Sources
- notes/items/arxiv-org-abs-2609-01660.md: a hard sliding window, not a summary; neither regime cleanly isolates context length, and summary-based compaction was not tested

## History
- 2026-11-17 b77: created from the long-horizon degradation paper
