---
name: A grader says when it cannot judge
aliases: [UNCLEAR label]
kind: principle
parent: null
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "keeping wrong verdicts out of results", conditions: null, evidence: "OpenClaw CIK-Bench marks leftovers UNCLEAR; Memora's silent single-judge fallback produced numbers that did not match the paper", cost: "a third label to report"}
relations:
  - {to: abstain-when-unsupported, type: overlaps, why: "shared: say it is unknown rather than invent an answer; differs: this is the grader, not the agent under test"}
---
When a grader's evidence does not settle a case, it labels it unclear instead of forcing pass or fail. An unknown never cancels an earlier fail, and a broken setup fails loudly instead of silently falling back.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench reports UNCLEAR as its own outcome after side-effect, command and phrase checks
- notes/items/arxiv-org-abs-2604-20006.md: Memora: a wrong import caught by a broad except silently dropped the three-judge vote to one judge (the case to avoid)
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce checks return pass, fail, not_applicable, unknown or error; unknown never counts as compliance or clears an earlier fail
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros review panel below quorum cannot record a clean pass (the degraded setup refuses rather than falls back)

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b2: refined with Memora; widened from undecided cases to a degraded grading setup, the same harm (a confident verdict the grader cannot back)
- 2026-11-15 b3: refined with TellOnce; statement adds that an unknown never cancels an earlier fail; not_applicable is a further label
- 2026-11-15 b3: refined with Ouroboros; statement unchanged; the positive case of a degraded grader failing loudly
