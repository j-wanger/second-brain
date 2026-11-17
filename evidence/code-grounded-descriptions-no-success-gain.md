---
name: "Grounding descriptions in source raised faithfulness, not success"
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Grounding tool descriptions in source code raised faithfulness scores but did not change task success (26 against 35 solved of 92, not significant).

## Sources
- notes/items/arxiv-org-abs-2602-14878.md: not significant
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: DeepEval faithfulness for parameter explanations rose from 0.6678332263383809 to 0.9101693838807241 between versions (n=194), which the README links to source grounding; LLM-judged

## History
- 2026-11-16 b55: created, from the MCP tool-description smells note
- 2026-11-17 b103: Sources line from the tool-description replication package
