---
name: Assert the weakest property the spec guarantees
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
A generated test asserts the weakest observable property the issue guarantees, and pins exact values only when the issue or docs fix them, so a correct fix is not failed by an over-specific test.

## Sources
- notes/items/arxiv-org-abs-2609-09133.md: ExecCritic test-writing prompt
- notes/items/arxiv-org-abs-2610-34487.md: Agentic-PBT tests only properties the code claims in its docstrings, comments or callers
- notes/items/red-anthropic-com-2026-property-based-testing.md: "only test properties that the code is explicitly claiming to have", from docstrings, comments, type hints or callers, the grounding rule for few false alarms
- notes/items/arxiv-org-abs-2610-39417.md: proposed telling a test designer not to assert details the intent does not state, such as exact messages or internal names (inferred, untested)
- notes/items/gh-guidepup-virtual-screen-reader.md: whole-log equality breaks on harmless wording changes; assert only what the interface promises (unmeasured)
- notes/items/gh-testing-library-user-event.md: user-event tests assert counts per event and a few targeted orderings, not a full snapshot, which couples tests to incidental order

## History
- 2026-11-16 f4: added from a miss found by verifier b4
- 2026-11-16 b9: Sources line from the SWE-bench Verified retirement writeup; statement unchanged
- 2026-11-16 f-b9: SWE-bench Verified retirement Sources line removed (verifier b9: a merge-judgment grader listed as a future direction does not support asserting the weakest guaranteed property; same topic only); statement unchanged
- 2026-11-16 b56: Sources line from the property-test writers study; statement unchanged
- 2026-11-16 b58: Sources line from the Anthropic red team property-based testing post; statement unchanged
- 2026-11-17 b75: Sources line from ExLabel
- 2026-11-17 b80: Sources line from virtual-screen-reader
- 2026-11-17 b80: Sources line from user-event
