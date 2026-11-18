---
name: A learned rule states where it must not fire
aliases: [exclusion scope, negative scope]
kind: principle
parent: lesson-states-the-class-not-the-case
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: rescore-earlier-tasks-after-evolving, type: supports, why: "a rule applied outside its scope is one way an evolved agent loses what it already did right"}
status: dropped
demoted_to: rule-scope-names-where-not-to-fire
---
Applied to a learned rule's scope: also state where it must not fire. Where most cases need no special knowledge, a rule without that exclusion is applied to cases already handled correctly and becomes a liability there.

## Implementations
- sources/repos/Infini-AI-Lab__hermit.md: the Hermit world-model learner's core rules count a claim that changes behaviour on episodes already handled correctly as a liability (unmeasured)

## History
- 2026-11-17 b96: created from the Hermit repo as a child of lesson-states-the-class-not-the-case: the class says where a rule applies; this adds where it must not
- 2026-11-18 c: demoted to technique rule-scope-names-where-not-to-fire on lesson-states-the-class-not-the-case: "Applied to a learned rule's scope": stating "where it must not fire" refines how the class in lesson-states-the-class-not-the-case is written.
