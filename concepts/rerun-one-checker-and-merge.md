---
name: One run of a model checker finds only part of what reruns find
aliases: [repeated audit runs, rerun and merge]
kind: principle
parent: coverage-then-selection
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: union-of-checkers-catches-more, type: overlaps, why: "shared: combining finders that miss different cases catches more; differs: here the finders are reruns of one checker on the same input, not checkers built by different methods"}
---
For a model-based checker, such as a reviewer or security auditor, repeated runs on the same input can find what one run misses, but merging their findings without a selector can also add false alarms.

## Implementations
- sources/repos/cloudflare__security-audit-skill.md: runs on the same repository are treated as additive; later runs reuse prior ledgers and findings to target gaps (unmeasured)
- sources/repos/google__elephant-goldfish-model.md: the review synthesizer may launch two independent instances of each reviewer and merge their findings, for recall against sampling variance (unmeasured)

## History
- 2026-11-17 b119: created from the security-audit-skill repo study; union-of-checkers-catches-more covers differently built checkers, and verifier b45 ruled reruns of one skill outside it
- 2026-11-17 f-b119: verifier b119 (log 16672): made a child of coverage-then-selection (the general case: more samples raise coverage) and reworded to say only what it adds, that a checker's findings need no selection; the roughly-half report moved to the finding one-audit-run-found-half
- 2026-11-17 b129: refined with the Elephant-Goldfish repo study; statement unchanged
- 2026-11-18 b166: statement reworded: merging verifier runs raised false alarms (merging-verifier-runs-added-false-alarms, evidence-), so "simply" no longer holds as settled
- 2026-11-18 f-b166: verifier b166 (log 22234): statement reworded so it no longer asserts as settled that the gain ships without a selector, the part merging-verifier-runs-added-false-alarms (evidence-) disputes
- 2026-11-18 b167: statement reworded: on subtle errors merging two verifier runs added catches with 0 false alarms (merged-verifier-runs-gained-on-subtle-plants, mixed), so adding false alarms is no longer asserted as settled
