---
name: Advice must be checked where it applies, not just held in context
aliases: [access-compliance gap, corrections as checks, runtime enforcement]
kind: principle
parent: null
hubs:
  - {hub: agent-self-correction, edge: used_for, part: "making a correction change later behaviour", conditions: "the check must be validated before it is trusted; most checks are model-judged", evidence: "TellOnce diagnostic (19 tasks, 29 checks): compliance 31.6% no rules, 55.0% all rules as text, 54.0% relevant rules only, 70.1% scoped rules plus checks during execution; ClawArena violations 73.6% to 34.7%, task scores within ~1.6 points; one model plays learner, judge and user", cost: "a check call at each action point"}
  - {hub: agent-memory, edge: used_for, part: "why recalled lessons go unused", conditions: null, evidence: "same", cost: null}
relations:
  - {to: separate-retrieval-from-use, type: supports, why: "the gap between having a rule and obeying it is the use half"}
  - {to: feedback-names-the-failure, type: supports, why: "a failed check returns the broken rule for repair"}
---
An agent that has a correction in memory or prompt often repeats the mistake. Attach the advice to the moments it applies (before an action, on an artifact, at delivery) as a check that can send work back.

## Implementations
- notes/items/arxiv-org-abs-2606-13174.md: TellOnce compiles user corrections into scoped rules with checks at pre_action, artifact and delivery, and caps repair at three rounds
- child: pre-action-checklist (the agent itself runs the advice as a checklist before risky actions)
- notes/items/arxiv-org-abs-2606-30306.md: ProjectMem (cited in always-on survey): a deterministic gate warns before the agent repeats a failed fix or edits a known-fragile file; no numbers
- bound: notes/items/arxiv-org-abs-2607-10608.md: a generic 'verify memory before acting' warning cut help and harm about equally; the check must be specific to the advice

## History
- 2026-11-15 b3: created from TellOnce as the general case of pre-action-checklist (both find advice as stored text weak and advice applied at the point of action strong)
- 2026-11-15 b3: refined with the always-on agents survey; statement unchanged; a code-only check at the action point
- 2026-11-15 b3: bounded with the Compliance Trap; statement unchanged; a blanket verify instruction is not a check
