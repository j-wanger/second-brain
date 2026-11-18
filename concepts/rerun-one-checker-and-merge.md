---
name: One run of a model checker finds only part of what reruns find
aliases: [repeated audit runs, rerun and merge]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: union-of-checkers-catches-more, type: overlaps, why: "shared: combining finders that miss different cases catches more; differs: here the finders are reruns of one checker on the same input, not checkers built by different methods"}
---
One run of a model-based checker, such as a reviewer or security auditor, finds only part of what repeated runs on the same input find. Rerun it and merge the findings rather than trusting one pass.

## Implementations
- sources/repos/cloudflare__security-audit-skill.md: the authors report one audit run found roughly half of what repeated runs found in total; later runs reuse prior ledgers to target gaps (unmeasured: no run counts given)

## History
- 2026-11-17 b119: created from the security-audit-skill repo study; union-of-checkers-catches-more covers differently built checkers, and verifier b45 ruled reruns of one skill outside it
