---
name: "Give each kind of memory its own retention policy, and keep rules verbatim"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Model summarization can compress hard rules as hard as chat logs. Classifying memory items by how much distortion their type tolerates and keeping constraints verbatim is one remedy; whether it beats type-blind selection or system-role placement is unsettled.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: an agent skill types every memory line as constraint, procedural, belief, preference or episodic and routes each type through its own retention policy, pinning constraints verbatim (unmeasured as a skill)
- sources/repos/searchsim-org__cikm26-knowledge-triage.md: the paper's reference operators compact, partition and retrieve by type, so constraints are never paraphrased

## History
- 2026-11-18 c: demoted from idea type-memory-by-distortion-tolerance: The statement is an observation plus 'one remedy... unsettled' ('keeping constraints verbatim'), a way to keep what must survive out of the lossy rewrite that persist-state-before-context-loss requires ('writes what it must keep').
