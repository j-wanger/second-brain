---
name: Agents ask only when the prompt makes asking expected
aliases: [ask channel is not enough, prompted clarification]
kind: principle
parent: ask-before-acting-when-ambiguous
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: restraint-needs-a-missing-permission, type: overlaps, why: "shared: agents rarely stop to hand a decision to a person unprompted; differs: here a prompt line that the task may be incomplete does raise asking, for some models"}
status: dropped
demoted_to: prompt-makes-asking-expected
---
Applied to getting the question asked: a way to ask is not enough, since agents rarely ask unless the prompt says the task may be incomplete. How well they tell vague tasks from complete ones differs by model.

## Implementations
- notes/items/arxiv-org-abs-2502-13069.md: the interaction prompt says the issue is incomplete and to ask specific non-code questions first, at most three times; one model also needed a mandatory clarification phase
- sources/repos/scaleapi__lhaw.md: varies the perceived cost of asking through user personas appended to the system prompt, from a supervisor waiting to help to a busy executive (unmeasured in the repo)

## History
- 2026-11-16 b49: created from Ambig-SWE; ask-before-acting-when-ambiguous is the general case, this adds that the prompt must make asking expected
- 2026-11-16 b63: models-ask-rarely-and-late (evidence+) attached from the clarification-timing paper; statement unchanged
- 2026-11-17 b91: Implementations line from SWE-Skills-Bench
- 2026-11-17 f-b91: SWE-Skills-Bench line removed (verifier b91, log 13515): a headless harness that forbids questions by design realizes neither the advice nor the failure
- 2026-11-17 f-b100: tool-deferral-cut-tokens-lost-asking detached (verifier b100, log 14454); statement unchanged
- 2026-11-17 f-b100: keep-ask-tool-out-of-deferral moved to small-always-loaded-layer (verifier b100, log 14470); statement unchanged
- 2026-11-18 b154: Implementations line from the LHAW repo study; statement unchanged
- 2026-11-18 c: demoted to technique prompt-makes-asking-expected on ask-before-acting-when-ambiguous: Opens 'Applied to getting the question asked': saying in the prompt 'the task may be incomplete' is a specific way to carry out 'raise the gap as one question' in ask-before-acting-when-ambiguous.
