---
name: A reviewer concern about an upstream decision pauses for the user
kind: technique
attached_to:
  - {to: review-checks-correctness-not-need, as: technique}
---
Cap plan and test review loops at 2 rounds plus 1 extension. A reviewer concern tagged as contradicting or deviating from an earlier step's decision pauses the loop for the user, since a downstream step never settles it alone.

## Sources
- sources/repos/nirecom__agents.md: skills/_shared/codex-review-loop.md and upstream-inconsistency-pause.md (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
