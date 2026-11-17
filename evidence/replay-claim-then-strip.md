---
name: Replay a claimed reproduction before passing it on, and strip it if it fails
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Before one agent's claim reaches the next, replay the claimed reproduction at the base commit in a sandbox; if it does not behave as claimed, delete the claim from the handoff.

## Sources
- notes/items/arxiv-org-abs-2608-04804.md: Scrouting verify_strip.py, about 100 lines with an injected executor; its value is inferred only, with no pass-through arm
- sources/repos/TransformerOptimus__superscout.md: code/gate/verify_strip.py; a claim of reproduced whose command exits 0 at the base commit is judged false and its repro block cut

## History
- 2026-11-16 b51: created from Scrouting
- 2026-11-17 b107: Sources line from the SuperScout repo (paper already stored)
