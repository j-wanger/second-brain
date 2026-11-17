---
name: Retrieved tools beat all tools in the prompt, in a small underspecified test
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On a web-search subset with one model, accuracy was 43.13% with retrieved tools, 18.20% with keyword pre-filtering and 13.62% with all tools in the prompt, at 1084, 1646 and 2134 prompt tokens; 20 trials per method, pool size unstated.

## Sources
- notes/items/arxiv-org-abs-2505-03275.md: RAG-MCP Table 1, qwen-max-0125; two different judges named, no intervals, no ablation of k, and 57% still wrong
- conflicts with: causal-one-tool-filter-on-oracle-goal
- conflicts with: tool-menu-hurt-weak-model-not-strong

## History
- 2026-11-17 b80: created from RAG-MCP
- 2026-11-17 f-b84: conflicts-with line added for causal-one-tool-filter-on-oracle-goal (verifier b84, log 12787): there keyword top-5 tools did worse than all tools
- 2026-11-17 b103: conflicts-with line to tool-menu-hurt-weak-model-not-strong, where keyword top-5 retrieval fell below all tools for both models shown
