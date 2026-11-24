---
name: In a controlled test, pooled same-team memory retrieval leaked other users' memories with no attacker, and only per-user partitioning or hard ownership gating stopped it
kind: finding
attached_to:
  - {to: agent-reads-with-askers-access, as: evidence+}
---
With no attacker, pooled same-team memory retrieval leaked another user's memories 70–100% of the time; per-user partitioning drove passive leakage to 0%; only hard post-retrieval ownership gating consistently restored the clean baseline; a softer mitigation cut leakage 70% to 50%.

## Sources
- sources/web/arxiv-2610-04195.md: proof-of-concept with 10 memories and 10 queries per user, top-k 3, two embedding methods and two models; the authors say the rates are not a population-level prevalence estimate for real deployments; no utility cost of partitioning reported

## History
- 2026-11-24 b184: created; evidence+ on agent-reads-with-askers-access: a store read without the asker's ownership returned other people's records even without an attack
