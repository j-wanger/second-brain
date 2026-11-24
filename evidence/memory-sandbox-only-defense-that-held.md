---
name: Across nine open models, agents stored malicious memory instructions almost always, and only isolating recalled memory from executable context stopped the attack for eight of nine models
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
In a 5,040-run factorial across nine open models, malicious instructions were stored over 97.5% of runs; five defenses failed to meaningfully cut the 88.6% baseline attack success; isolating recalled memory from executable context reached 0% for eight of nine models.

## Sources
- sources/web/arxiv-2605-08442.md: simulated tools, and the authors do not claim deployment-level exploit rates; not powered for small or moderate partial-efficacy effects; instruction-level hardening was overridden for seven of nine models; no defense tested at the store stage (write-time or provenance)

## History
- 2026-11-24 b184: created; evidence+ on untrusted-input-cannot-choose-actions (detection-style defenses failed, structural isolation held) and agent-writable-state-is-attack-surface (stored instructions acted at recall)
- 2026-11-24 f-b184: verifier b184: statement keeps the source's 'meaningfully' and the name limits the sandbox result to eight of nine models
