---
name: "Hiding survivors or giving coverage instead cut bug detection"
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
On 50 bugs: full loop 54%, no loop 26%, survivors hidden 40%, coverage feedback only 34%, rule-based mutants 46%; no significance tests, and 54 against 46 is a 4-bug difference.

## Sources
- notes/items/arxiv-org-abs-2602-08146.md: Table 3; one model
- conflicts with: intent-summary-beat-mutant-feedback

## History
- 2026-11-16 b55: created, from the AdverTest paper note
