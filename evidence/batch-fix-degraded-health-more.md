---
name: An agent batch fix pass degraded code health more often than it improved it
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
  - {to: keep-refactors-apart-from-fixes, as: evidence+}
---
After an agent batch fix pass over review findings, median code health was unchanged, and degradations outnumbered improvements (158 to 94 for one model).

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: three models; frozen prompts, temperature 0

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
- 2026-11-17 f-b64: also attached to keep-refactors-apart-from-fixes as evidence+ (verifier b64, log 9907)
