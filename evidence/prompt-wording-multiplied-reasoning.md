---
name: Prompt wording multiplied reasoning cost with no success gain
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On 24 small coding tasks, "develop several approaches, compare, implement the best" raised reasoning tokens 2.4-7.4x with no success gain (96.5% vs 95.2%); deep-thinking wording raised it 1.6-2.2x; verbatim restatement cost about 1.0x.

## Sources
- notes/items/arxiv-org-abs-2608-01347.md: 4,644 preregistered runs, 18 prompt variants; discordant blocks 26:13 favour baseline; certainty wording raised reasoning 1.3-1.9x and output 4.1x on Claude Code

## History
- 2026-11-16 b59: created from the prompt-induced waste benchmark
