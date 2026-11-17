---
status: dropped
dropped_why: "verifier b80, log 12228: the source cannot say whether Figure 3 measures all tools loaded or RAG-MCP's own retrieval, so it does not support keep-loaded-context-small"
name: Tool selection held below about 30 tools and mostly failed beyond 100
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
With one correct tool schema among N distractors on web-search tasks, selection succeeded above 90% below about 30 tools, was mixed at 31-70, and mostly failed beyond about 100. The paper leaves unclear which method this measures.

## Sources
- notes/items/arxiv-org-abs-2505-03275.md: RAG-MCP section 4.1, Figure 3; N from 1 to 11,100 drawn from about 4,400 servers; the results paragraph is broken in the published HTML

## History
- 2026-11-17 b80: created from RAG-MCP
- 2026-11-17 f-b80: dropped (verifier b80, log 12228: the source cannot say whether Figure 3 measures all tools loaded or RAG-MCP's own retrieval, so it does not support keep-loaded-context-small)
