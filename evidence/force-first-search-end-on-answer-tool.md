---
name: Force the first call to be a search and end the run only through an answer tool
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Enforce tool order with deterministic tool rules: the first call must be a search, the agent may keep searching, and the run ends only when it calls an answer tool.

## Sources
- notes/items/letta-com-blog-benchmarking-ai-agent-memory.md: locomo_benchmark.py InitToolRule, ContinueToolRule and TerminalToolRule

## History
- 2026-11-16 b61: created from Letta's LoCoMo benchmarking post
- 2026-11-19 b169: moved from keep-loaded-context-small to answers-code-reads-go-through-typed-tools (consolidation): run ends only through an answer tool; nothing about standing context size
