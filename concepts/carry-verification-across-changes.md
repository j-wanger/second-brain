---
merged_into: propagate-invalidation
name: Verification carries across a change when its reason still holds
aliases: [inherited evidence, carry checks forward]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: bind-check-to-hash, type: contrasts, why: "that idea voids a result on any write in between; this one keeps a result across an unrelated change if the diff, the contract it proved and why that is unaffected are recorded"}
---
Verification can carry across a change without rerunning everything: rerun the checks whose assumptions the change touched or whose relevance is uncertain, and carry the rest forward with the diff, the contract proved and why it is unaffected, labelled inherited.

## Implementations
- sources/repos/HKUDS__nanobot.md: a maintainer workflow reruns checks whose assumptions changed, carries other evidence with the intervening diff, the contract and the reason, and keeps inherited evidence apart from a fresh run (unmeasured)
- sources/repos/microsoft__lage.md: AGENTS.md scales checks to the change: full CI for complex production code, focused package tests for test-only changes, formatting only for comment-only ones, and the agent reports which checks it skipped (unmeasured)

## History
- 2026-11-17 f-b94: created (verifier b94, log 13866): the note states this as an idea, and it contradicts the signed-off bind-check-to-hash rather than carrying it out; replaces the technique carry-evidence-with-its-reason, now dropped
- 2026-11-17 f-fix-b95: merged into propagate-invalidation (verifier fix-b95, log 14325): that idea and its technique evidence-declares-invalidation-dependencies already say to keep evidence a change did not touch and revalidate what depends on it; the nanobot line, aliases and the contrasts relation to bind-check-to-hash moved there
- 2026-11-18 b141: refined with the lage repo study; statement unchanged
