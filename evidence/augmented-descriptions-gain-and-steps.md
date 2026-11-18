---
name: "Fuller tool descriptions raised success but added steps"
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
Fully augmented tool descriptions raised success a median 5.85 points and evaluator score 15.12%, but steps rose 67.46%; 13 of 24 runs improved and 4 regressed. Baselines for three models were copied, not re-run.

## Sources
- notes/items/arxiv-org-abs-2602-14878.md: Sec 4.5, MCP-Universe; apparently single runs
- sources/repos/codescene-oss__codescene-mcp-server.md: secondhand summary of the same study in a tool repo's docs: +5.85 points, +15.12%, steps +67.46%, regressed in 16.67% of cases

## History
- 2026-11-16 b55: created, from the MCP tool-description smells note
- 2026-11-17 b119: Sources line from the codescene-mcp-server repo study; statement unchanged
