---
name: Make the full check a required merge check
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Make the full check a required status in branch protection, restrict direct pushes and audit bypass accounts; a CI run alone does not prevent a merge.

## Sources
- notes/items/pydevtools-com-handbook-how-to-how-to-stop-ai-agents-from-bypassing-pre-commit-h.md: the guide's fifth layer; CI runs the all-files check with SKIP unset and no continue-on-error

## History
- 2026-11-16 b48: created from the pydevtools pre-commit bypass guide
