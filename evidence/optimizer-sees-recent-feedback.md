---
name: Show the optimizer its recent feedback, and read repeats as too-small changes
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Give the rewriting call its last N feedbacks; a momentum variant also shows past values and says that similar feedback across steps means the changes are insufficient.

## Sources
- notes/items/gh-zou-group-textgrad.md: TextGrad optimizer_prompts.py, gradient memory and momentum (unmeasured)

## History
- 2026-11-17 b73: created from the TextGrad repo study
