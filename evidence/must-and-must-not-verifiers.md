---
name: Per-task code verifiers for what must and must not happen
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Grade each task with several code verifiers over the final state of files and mock services, each tagged expected output or incorrect behavior that must not happen (often exact counts); strict pass needs every one.

## Sources
- notes/items/arxiv-org-abs-2607-25398.md: 824 verifiers, 3 to 27 per task, 72% expected output and 28% incorrect behavior; the reward file holds the mean per-criterion score while the paper ranks on strict pass
- sources/repos/surge-ai__handbook.md: tests/rubrics.json and sop_verifier.py; each rubric item has its own verify() over final file and service state

## History
- 2026-11-16 b18: created from HANDBOOK.md
- 2026-11-16 f-b18: HANDBOOK.md fail-open must-not detail moved to guard-fails-closed Implementations (verifier b18)
- 2026-11-18 b158: Sources line from the HANDBOOK.md repo study; statement unchanged
