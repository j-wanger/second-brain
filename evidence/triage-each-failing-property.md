---
name: "Triage each failing property test before reporting"
kind: technique
attached_to:
  - {to: revise-self-tests-or-code, as: technique}
  - {to: measure-checker-on-a-panel, as: technique}
---
After each failing test, triage reproducibility, input legitimacy (do callers validate first?), whether the property is claimed, and impact; a false alarm sends the agent back to refine the generator, and passing tests are checked as meaningful.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: hypo.md step 5
- notes/items/gh-mmaaz-git-agentic-pbt.md: step 5 rubric; a passing test is checked for trivial inputs or testing only a wrapper
- notes/items/arxiv-org-abs-2610-34487.md: Agentic-PBT prompt hypo.md, part 4; true-positive rate on sampled failures still only 30%
- notes/items/red-anthropic-com-2026-property-based-testing.md: triage rubric inside the hypo command; unmeasured on its own

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 b55: Sources line added, from the agentic-pbt repo note
- 2026-11-16 m-b55: merged in triage-failure-before-report (b56, the same hypo.md triage of a failing property test); its Sources line moved here and its attachment to checks-judged-by-action
- 2026-11-16 m-b55: merged in triage-failure-by-repro-and-claim (b58, the same hypo.md triage rubric, from the Anthropic red team post); its Sources line moved here
- 2026-11-16 f-b56: attachment to checks-judged-by-action (carried in from triage-failure-before-report) replaced by measure-checker-on-a-panel (verifier b56, log 8635): filtering false alarms before reporting is about a checker rejecting correct work, not retiring checks nobody acts on
