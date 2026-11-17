---
name: An experience-bank labeller beat general coding agents at a fraction of the tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Labelling task clarity and test adequacy, ExLabel had the best F1 in all 12 settings (test-coverage F1 about 72-80 on Python); Claude Code and Codex scored F1 at most 52.6 at 10-40x the tokens. Few positives, no repeats.

## Sources
- notes/items/arxiv-org-abs-2610-39417.md: ExLabel Table 3; clarity F1 stayed 25-38 on the multilingual set; temperature 0.7

## History
- 2026-11-17 b75: created from ExLabel
