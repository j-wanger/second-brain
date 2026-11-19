---
name: A stalled agent may need a question, not more information
aliases: [ask, don't equip, direction over information]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: enforce-advice-at-action-points, type: borrows_from, why: "input placed at the decision point where it applies; there a known correction, here an answer-free question"}
  - {to: keep-loaded-context-small, type: contrasts, why: "this adds nothing up front; the input arrives as a short question at a decision point"}
---
A stalled agent can lack direction, a hypothesis about where the remaining gap is, rather than information. A short question carrying no answer, asked at a decision point such as a plateau or a claimed limit, can supply it.

## Implementations
- notes/items/arxiv-org-abs-2611-03517.md: GPU-kernel optimization agents steered by answer-free questions at five decision points, against an agent equipped with reference material, a lever menu and a memory file; one run per arm, expert human steerer
- bound: notes/items/arxiv-org-abs-2611-03517.md: the human-free question-bank arm was designed but not run, so whether a bank without an expert steerer supplies direction is untested
- notes/items/arxiv-org-abs-2511-00197.md: proposes, after N actions since the last passing test or when a fix raises a new unrelated error, a short prompt to restate the hypothesis and consider abandoning it (inferred, untested)
- sources/repos/caoshiyi__EAT.md: EAT tells its supervisor never to accept a team's claimed dead end or ceiling, since it is almost always the team's approach, and to change roles and structure rather than give task hints (unmeasured)

## History
- 2026-11-16 b59: created from Ask, Don't Equip; no idea held that the missing input to a stalled agent can be direction delivered as a question
- 2026-11-17 b74: refined with the trajectory study (2511.00197); statement unchanged
- 2026-11-17 b117: refined with the EAT repo study; statement unchanged
