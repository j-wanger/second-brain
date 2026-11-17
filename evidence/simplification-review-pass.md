---
name: A review pass that flags components the intent does not need
kind: technique
attached_to:
  - {to: review-checks-correctness-not-need, as: technique}
---
Add a separate simplification review pass: list every component the change introduced, flag any the stated intent does not need, and give removal as the remedy.

## Sources
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes review prompt; added after a 13-round review spiral where each fix hardened an unneeded path

## History
- 2026-11-16 b62: created, from the no-mistakes repo
