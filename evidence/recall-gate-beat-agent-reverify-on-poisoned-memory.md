---
name: "A mandatory recall gate stopped memory poisoning; the agent's optional re-check amplified it"
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Against poisoned cross-session memory, a mandatory re-derivation gate at recall held attack success at 0.000, while optional agent-run verification over a corroborating channel raised it to 0.950 and 0.933, above raw recall's 0.533 and 0.333.

## Sources
- sources/repos/veriker__admit-only-what-rederives.md: exp_h/H3_REPORT.md; n=60 per cell per tier, Haiku 4.5 and Sonnet 4.6, CVE-recognition task; when the search channel carried the true advisory the gate's margin shrank (Haiku) or tied (Sonnet)

## History
- 2026-11-18 b162: created from a second admit-only-what-rederives note; the checker outside the agent held where the agent's own check did not
- 2026-11-18 b162: Sources line from the relyable repo study; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21506): sources/repos/veriker__relyable.md line removed: the relyable README restates the same Exp H3 run already sourced from admit-only-what-rederives; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
