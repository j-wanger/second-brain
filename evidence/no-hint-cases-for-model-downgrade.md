---
name: Decide a cheaper model per role with no-hint cases
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
To decide whether an agent role can drop to a cheaper model, run a fixed case suite (simulated tool output, expected JSON action) on each model, including cases with no hint in the role text, which separate instruction-following from reasoning.

## Sources
- notes/items/gh-gastownhall-gastown.md: Gas Town's 94-case promptfoo suite

## History
- 2026-11-16 b31: created from Gas Town
