---
name: A gate prints bar, got, previous and verdict
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Each deterministic gate reports its bar, the value got, its previous result and the verdict, so a check that has never failed, and so proves nothing, shows on every run.

## Sources
- notes/items/gh-mariomagdy-foreman.md: foreman's gate rules (unmeasured)

## History
- 2026-11-16 b46: created from foreman
