---
name: One agent ran tests six times against a prompt budget of one
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
Given a prompt budget of one test run, Claude Code made 6.1-6.4 test attempts per instance, while Codex mostly obeyed (about 1.2).

## Sources
- notes/items/arxiv-org-abs-2606-26978.md: To Run or Not to Run, RQ2 Quota-1; the quota prompt urged spending the budget ("Unused budget is wasted opportunity!"), a confound
- sources/repos/mathieu0905__To_Run_Or_Not_To_Run.md: compliance table; Quota-1 6.39 attempts per task for Claude Code, 1.24 for Codex; under Prohibited Claude Code still attempted 0.79, Codex 0.00

## History
- 2026-11-16 b51: created from To Run or Not to Run
- 2026-11-16 f-b51: Codex Lite quota-mode Sources line removed (verifier b51, log 7703): a resolve-rate result, not a budget ignored; logged as none
