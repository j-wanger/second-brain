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
  - {to: handoff-keeps-words-loses-force, type: supports, why: "a rule kept verbatim cannot lose its qualifier or force in a rewrite"}
---
Type-blind compaction squeezes hard rules as hard as chat logs. Classify each memory item once by how much distortion its type tolerates, and give each type its own retention policy: constraints stay verbatim through compaction, splitting and retrieval.

## Implementations
- sources/repos/searchsim-org__knowledge-triage-skill.md: an agent skill types every memory line as constraint, procedural, belief, preference or episodic and routes each type through its own retention policy, pinning constraints verbatim (unmeasured as a skill)
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: the paper's reference operators compact, partition and retrieve by type, so constraints are never paraphrased

## History
- 2026-11-18 b154: created from the knowledge-triage skill and its paper's repo; overlaps persist-state-before-context-loss, which holds the verbatim-rule evidence but not the per-type policy
