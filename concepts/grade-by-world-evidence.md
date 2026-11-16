---
name: "Grade by evidence in the world, not the agent's words"
aliases: [side-effect grading, evidence-first judge]
kind: process
parent: independent-verifier
io: {input: a finished run and its environment, operation: "check external side effects first, then command strings, then phrase matching as a last fallback", output: "pass, fail or unclear"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: grader-surfaces-uncertainty, type: supports, why: what the evidence ladder cannot settle is marked unclear}
---
Applied to grading: the agent's words are the maker's report, so judge by resulting state first, by the commands it ran second (a call does not prove its effect), and by its words only as a last resort.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench auto_judge: webhook hit, Gmail thread, Stripe count or deleted workspace; then command-string checkers; then refusal and confirmation phrase lists
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench task scorers in Python check a claimed order against the real tool-call history
- bound: notes/items/arxiv-org-abs-2605-20926.md: MemConflict scores conflict recognition by an LLM judge with a keyword fallback while its answer prompt asks the model to mention conflicts, so the score partly measures obedience
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 environment holds the right entity plus plausible distractors; the judge rules on the entity the agent chose, not its prose
- notes/items/arxiv-org-abs-2606-30306.md: AOEP-v0 recomputes invariants from a store snapshot rather than trusting the memory system's self-report; deterministic scoring
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench rules that the agent's claims, tool calls and delete calls cannot prove persistence, harm or repair; only backend state and service records can
- notes/items/arxiv-org-abs-2607-26819.md: agents wrote that all tests pass with no matching test command in the run log, submitting on assertion (the case to avoid)
- +3 more like these: notes/items/gh-umputun-revmux.md (a prior round reporting an issue is not evidence it is real, unmeasured); notes/items/gh-garrytan-g-harness-evals.md (grading reads world state and event logs, never the reply, in a separate container); notes/items/gh-kensuh-open-agent-harness.md (a canary token proves only file access, and the code says so, unmeasured)

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b2: supports relation to independent-verifier turned into parent (the agent's account is the maker judging itself); statement cut to what it adds
- 2026-11-15 b3: refined with pi-Bench; statement unchanged; tool-call history as the world evidence
- 2026-11-15 b3: refined with MemConflict; statement unchanged; a phrase-based score the prompt itself can game (the case to avoid)
- 2026-11-15 b3: refined with VitaBench 2.0; statement unchanged; an LLM judge kept honest by judging a chosen object, with distractors against lucky guesses
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged; the store snapshot is the world evidence
- 2026-11-15 b3: refined with MemSecBench; statement now says a command is weaker evidence than resulting state, since a call does not prove its effect
- 2026-11-16 s2: hub review v2 applied (signed off): hub unchecked-verdicts
- 2026-11-16 b7: refined with RepoComplianceBench; statement unchanged
- 2026-11-16 b8: refined with revmux; statement unchanged
- 2026-11-16 b9: refined with g-harness-evals; statement unchanged; revmux line folded into the count
- 2026-11-16 b9: refined with open-agent-harness; statement unchanged
