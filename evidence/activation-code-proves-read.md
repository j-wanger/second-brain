---
name: "A returned activation code is a clue to availability"
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Plant a random activation code in each instruction body and require the task answer to include it. A returned code is a clue that the marker was available, not proof the full body was delivered, read or correctly used.

## Sources
- notes/items/arxiv-org-abs-2609-35692.md: the probe task; the note prefers logging file reads as simpler
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-eval run_triggers.py plants a token unique to each attempt only in a synthetic skill body and asks the reply to begin with it; unmeasured

## History
- 2026-11-17 b81: created from the progressive-disclosure skills report
- 2026-11-17 f-b117: Sources line from the BMAD-METHOD repo, moved from the dropped per-attempt-canary-skill-load (verifier b117); statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-idea-rewordings-2026-11-26.md); Atlas recording at the evaluation theme closeout.
