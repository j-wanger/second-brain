---
name: An agent's own failing test may be wrong, not only its code
aliases: [mutable self-tests, tests as a thinking step]
kind: principle
parent: self-correction-needs-external-signal
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: checker-sees-intent-not-code, type: bounds, why: "tests revised beside the code can drift into agreement with it and then miss what the code misses"}
---
Applied to tests an agent writes for itself: after a failing run, it asks whether code or test is wrong and may correct either from the requirements. Code and tests agreeing is not enough when both share a mistake.

## Implementations
- notes/items/arxiv-org-abs-2608-16742.md: TDD-Agent writes tests first, then may revise tests or code after each run of its own tests; a failing run prompts it to ask which side is wrong

## History
- 2026-11-16 b52: created from TDD-Agent as a child of self-correction-needs-external-signal; adds that a self-written check is revisable, not a fixed signal
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/7 (sources/owner/2026-11-26-walkthrough-verification-7-repair-loops-and-acceptance.md); reviewer-accepted wording (review/verification-7-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 verification closeout: metadata aligned with the approved verification/7 (review/verification-7-metadata-2026-11-26.json): relation why (to checker-sees-intent-not-code)
