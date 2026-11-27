---
name: "Organize mechanisms and failures by the run boundary"
aliases: [harness versus factory layer, cross-run layer]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: "record-harness-version", type: "supports", why: "both keep a result from being credited to the harness when another layer produced it; this one organizes evidence by the layer a mechanism belongs to, without by itself determining cause"}
---
The run boundary can organize evidence: inside one run is the harness; coordinating runs or holding state a later run reads is the cross-run layer. It does not prove cause; several layers may contribute.

## Implementations
- notes/items/arxiv-org-abs-2611-06946.md: five layers (domain, factory, harness, model, plant) with criteria C1-C3; a static file every run merely loads is not cross-run; usefulness untested, one operator, four weeks (unmeasured)

## History
- 2026-11-16 b34: created from the software-factory boundary study; no idea assigned mechanisms to layers
- 2026-11-27 evaluation closeout: relation why (to record-harness-version) revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal attribute-by-run-boundary@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
