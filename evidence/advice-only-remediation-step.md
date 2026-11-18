---
name: A separate step turns a failure into fix advice; the coder starts fresh
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
A separate remediation step sees the code and the failure text (input, expected and observed output) and only says what to fix; the coder then gets that advice with the original prompt and its last answer, no history.

## Sources
- notes/items/arxiv-org-abs-2402-13521.md: main.py verify_solution

## History
- 2026-11-16 b49: created from TGen
- 2026-11-18 b148: Sources line from the TGen OSF archive
- 2026-11-18 f-b148: verifier b148 (log 19799): the item was created from the TGen paper note's main.py verify_solution; the archive line restated the same remediation step from the same code; osf__tgen-e3jy6 line removed; statement unchanged
