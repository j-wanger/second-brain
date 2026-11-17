---
name: "Score tool descriptions on six parts; below 3 is a smell"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Score each tool description 1-5 on purpose, usage guidelines, limitations, parameter explanation, length and completeness, and examples; a part below 3 is a smell. Scores come from a model, and the length part rewards verbosity.

## Sources
- notes/items/arxiv-org-abs-2602-14878.md: Sec 4.1, description_evaluation_prompt.py
- sources/repos/SAILResearch__mcp-tool-description-augmentation.md: description_evaluation_prompt.py; overall score ((sum - 6) / 24) * 100, and a description is Bad if any part scores below 3 or examples replace it

## History
- 2026-11-16 b55: created, from the MCP tool-description smells note
- 2026-11-17 b103: Sources line from the tool-description replication package
