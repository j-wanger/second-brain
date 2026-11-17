---
name: Plain continuation beat kill-and-restart on solve rate and tokens
kind: finding
attached_to:
  - {to: spend-before-the-run, as: evidence+}
---
Continuing every run gave a higher solve rate at lower mean tokens than restart policies in 216 of 224 configurations. Success and failure on one task separated only late, too late to leave budget for a restart.

## Sources
- notes/items/arxiv-org-abs-2610-35971.md: Table VI and section V; open-weight models, Python SWE-bench-style tasks, transcript-token cost only; replay cannot model a restart that sees new context
- conflicts with: fresh-start-helped-weak-models

## History
- 2026-11-16 b10: created from the continue-or-restart paper
- 2026-11-16 b50: conflicts-with line added for fresh-start-helped-weak-models (Debugging Decay Index); statement unchanged
