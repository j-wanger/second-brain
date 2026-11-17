---
name: "No fixed set of description parts was best"
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Across five model-domain pairs no single set of description parts was best; dropping examples never caused a significant loss, and purpose plus guidelines alone beat the full text once because a vague limitations line confused the model.

## Sources
- notes/items/arxiv-org-abs-2602-14878.md: component ablation
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: McNemar files: dropping examples was not significant in any of 5 domains (web_search 9 vs 4, p=0.2672574931543847); full against best subset not significant either, though a chi-squared file, the wrong test for paired data, flags the subset

## History
- 2026-11-16 b55: created, from the MCP tool-description smells note
- 2026-11-17 b103: Sources line from the tool-description replication package
