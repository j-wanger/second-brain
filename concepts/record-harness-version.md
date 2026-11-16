---
name: Record the harness version with every result
aliases: [harness drift, pin the scaffold version]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: ablation-ladder, type: supports, why: "an unrecorded harness change is an ingredient that moved between rungs"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: harness and model interact; differs: this treats harness drift as a confound in any comparison, not as aids to retire"}
---
A change in an agent's quality or cost can come from its harness (prompt, tools, context handling, loop) with the model unchanged. Record harness and model version with every result, and compare results only within one version.

## Implementations
- notes/items/arxiv-org-abs-2607-03691.md: 35 releases of one coding-agent harness run with the model fixed and self-hosted, so no silent provider updates

## History
- 2026-11-16 b10: created from the harness-evolution study; no idea covered harness drift as a confound
