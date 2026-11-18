---
name: Give each kind of memory its own retention policy, and keep rules verbatim
aliases: [knowledge triage, type-aware compaction, compaction cliff]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: persist-state-before-context-loss, type: overlaps, why: "shared: what must survive when context shrinks is kept out of the lossy rewrite; differs: this one classifies every item by type and sets a policy per type, that one has the agent write what it must keep to durable storage"}
  - {to: learn-the-context-policy, type: contrasts, why: "this one fixes the policy per type by hand; that one learns the policy from runs, and a fixed per-type budget measurably lost beliefs"}
  - {to: share-full-traces-between-agents, type: supports, why: "a rule kept verbatim cannot lose its qualifier or force in a rewrite"}
status: dropped
demoted_to: type-memory-by-distortion-tolerance
---
Model summarization can compress hard rules as hard as chat logs. Classifying memory items by how much distortion their type tolerates and keeping constraints verbatim is one remedy; whether it beats type-blind selection or system-role placement is unsettled.

## Implementations
- sources/repos/searchsim-org__knowledge-triage-skill.md: an agent skill types every memory line as constraint, procedural, belief, preference or episodic and routes each type through its own retention policy, pinning constraints verbatim (unmeasured as a skill)
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: the paper's reference operators compact, partition and retrieve by type, so constraints are never paraphrased

## History
- 2026-11-18 b154: created from the knowledge-triage skill and its paper's repo; overlaps persist-state-before-context-loss, which holds the verbatim-rule evidence but not the per-type policy
- 2026-11-18 f-b154: statement hedged (verifier b154, log 20527): cheap-baselines-closed-compaction-gap (a type-blind selector kept 0.9926 of constraints at ratio 0.5) and system-role-rule-survived-truncation are attached evidence-, so the statement no longer asserts type-blind compaction squeezes rules, nor that typing beats type-blind selection or role placement
- 2026-11-18 c: demoted to technique type-memory-by-distortion-tolerance on persist-state-before-context-loss: The statement is an observation plus 'one remedy... unsettled' ('keeping constraints verbatim'), a way to keep what must survive out of the lossy rewrite that persist-state-before-context-loss requires ('writes what it must keep').
