---
name: Encode hand-derived run analyses in a script so corrections persist
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Archive every run's composed prompts, raw outputs and per-stage findings, and analyse them with a script that encodes each measurement's corrected reading, so an agent proposing edits to its own prompts starts from conclusions, not re-derived numbers.

## Sources
- sources/repos/umputun__revmux.md: .claude-plugin/skills/revmux/scripts/analyze-corpus.py; three hand-derived conclusions had been retracted

## History
- 2026-11-18 b161: created from the revmux repo note
