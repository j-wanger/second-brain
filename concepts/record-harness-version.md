---
name: Record the harness version with every result
aliases: [harness drift, pin the scaffold version]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: a result belongs to one model plus harness; differs: that idea is about who picks a change"}
  - {to: ablation-ladder, type: supports, why: "an unrecorded harness change is an ingredient that moved between rungs"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: harness and model interact; differs: this treats harness drift as a confound in any comparison, not as aids to retire"}
---
A change in an agent's quality or cost can come from its harness (prompt, tools, context handling, loop) with the model unchanged. Record harness and model version with every result, and compare results only within one version.

## Implementations
- notes/items/arxiv-org-abs-2607-03691.md: 35 releases of one coding-agent harness run with the model fixed and self-hosted, so no silent provider updates
- notes/items/arxiv-org-abs-2610-38610.md: each recorded repair score names its executor (model id, harness version, decoding settings), so scores go stale when the model behind a pinned name changes (unmeasured)

## History
- 2026-11-16 b10: created from the harness-evolution study; no idea covered harness drift as a confound
- 2026-11-16 b11: refined with Repairs for Whom; overlaps relation to select-changes-with-the-deployed-agent; statement unchanged
- 2026-11-16 b11: refined with runner-images issue 14326; statement unchanged
- 2026-11-16 f-b11: runner-images issue 14326 line removed (verifier b11: antivirus state on a machine is not the agent harness or model); statement unchanged
- 2026-11-16 b13: pin-the-verifier (technique) attached; statement unchanged
