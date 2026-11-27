---
name: "Check the reported model against a required identity"
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Where a required model identity matters, compare the response's reported model with the expected backend and block on a mismatch. Record requested, reported and unknown identity apart; a reported field is evidence, not proof.

## Sources
- notes/items/arxiv-org-abs-2611-01135.md: Sec. 6.3, openai_client.py lines 89-91

## History
- 2026-11-16 b19: created from the prompt-search null-result paper
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
