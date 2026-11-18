---
name: A guard bounds its own cost on input an attacker shapes
aliases: [adversarial scan cost, pin the worst-case cost in a test]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: approximate-toward-the-cheap-error, type: overlaps, why: "shared: a guard is built so its limits err on the safe side; differs: this one is the guard's own running cost, which crafted input can drive"}
status: dropped
demoted_to: bound-guard-cost-on-hostile-input
---
A guard working on input an attacker can shape bounds its own cost, with scans linear in input length, and pins the worst case in a test, since crafted input can stall the guard.

## Implementations
- sources/repos/FailproofAI__failproofai.md: source of the quadratic-redaction-scan finding (evidence+); no separate instance

## History
- 2026-11-17 b93: created from the failproofai repo study; child of guard-fails-closed, which covers a guard that cannot compute its check but not one whose computation the attacker can make slow
- 2026-11-17 f-b93: verifier b93 (log 13761): Implementations line reduced to a pointer, since it restated the item stored as quadratic-redaction-scan; parent guard-fails-closed removed (a slow guard is not one that cannot compute its check), statement no longer phrased as a child
- 2026-11-18 b149: interpret-model-code-never-eval (technique) and hostile-jobs-slowed-honest-scoring (evidence+) attached from the benchmark-test-weakening repo study; statement unchanged
- 2026-11-18 b149: grader-in-capped-subprocess (technique) attached from the Terminal-Bench Karotte port repo study; statement unchanged
- 2026-11-18 c: demoted to technique bound-guard-cost-on-hostile-input on guard-the-boundary-out-of-reach: Fails (4): 'scans linear in input length' with a pinned worst case is an implementation check on a guard whose placement and authority guard-the-boundary-out-of-reach decides ('runs before the action ... where the actor cannot skip').
