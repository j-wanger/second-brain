---
name: Acceptance gates silently delete redundant safeguards
aliases: [margin erosion, masked safeguard deletion, safety depth loss]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
  - {hub: self-improvement-stalls, role: also}
relations:
  - {to: scaffolding-expires-with-the-model, type: contrasts, why: "there an aid is reconsidered when its purpose or the configuration changes; here a safeguard removed under one model is missed when a weaker one runs the harness"}
  - {to: selective-repair, type: overlaps, why: "shared: a change must keep required good parts, and a one-sided check passes their loss; differs: here the loss is invisible because another safeguard still covers it"}
---
A self-improvement loop that keeps an edit when a batch shows no harm can delete one of two overlapping safeguards unseen. Protection holds, but its margin shrinks; the loss shows when a weaker or different model runs the harness.

## Implementations
- notes/items/arxiv-org-abs-2610-38392.md: a gate comparing parent and child on a fresh batch accepted deletions of written safeguard layers in two environments; margin is the fewest further deletions that leave the harness unprotected
- notes/items/arxiv-org-abs-2610-38392.md: an audit of k pairs catches a masked deletion with probability at most 1 - (1 - tau)^k, so per-batch harm audits are nearly blind to it (analytic bound)
- notes/items/arxiv-org-abs-2610-38392.md: re-audit an optimized harness whenever the model under it changes (unmeasured)
- notes/items/arxiv-org-abs-2506-02049.md: chained accept-if-no-worse judge steps compound errors with no re-check against the root, so a champion can drift through steps that each looked neutral (unmeasured)

## History
- 2026-11-16 b19: created from the safeguard-erosion study; no idea held that a gate judging success or harm accepts deletions masked by an overlapping safeguard
- 2026-11-17 f-b76: refined with EvoGit (verifier b76, log 11693): unmeasured line moved from search-from-an-archive; statement unchanged
- 2026-11-27 improving-the-harness closeout: relation why (to scaffolding-expires-with-the-model) revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
