---
name: Semantic frames stopped trace buckets mixing tasks
kind: finding
attached_to:
  - {to: profile-agent-budget-by-semantic-labels, as: evidence+}
---
Folding 183,714 system effects from 325 agent sessions without semantic frames put 90.402% of weight in buckets mixing several tasks; session tags cut that to 84.407%, prompt tags to 36.722%.

## Sources
- sources/repos/eunomia-bpf__agentsight.md: evaluation-claims-setup; one machine's own histories, recorded as dirty provenance; mechanism only, no user-utility or human tag-adequacy data

## History
- 2026-11-17 b124: created from the AgentSight repo study
- 2026-11-17 f-b124: moved from judge-part-changes-by-whole-run to profile-agent-budget-by-semantic-labels (verifier b124, log 17266)
