---
name: Cutting context tokens raised the billed cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With success at 96 to 98% on every arm, a tool-output compressor cut estimated tokens 38.4% yet raised billed cost 6.8%, and a proxy raised it 48.4%. Per-task token reduction against cost change gave Pearson r = 0.15.

## Sources
- notes/items/arxiv-org-abs-2607-12161.md: Claude Code with Anthropic pricing; in a Codex replication the proxy saved 12 to 14%; a third tool's -2.7% did not hold on the holdout

## History
- 2026-11-16 b18: created from Token Reduction Is Not Cost Reduction
