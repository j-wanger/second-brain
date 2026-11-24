---
name: On one tau-bench domain with gpt-4o, a single agent fell off with distractor domains and a relaying supervisor trailed a handoff swarm
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
  - {to: agent-as-tool-or-handoff-by-turn-owner, as: evidence+}
---
On tau-bench retail with gpt-4o, a single agent fell off sharply with two or more distractor domains; a swarm architecture slightly outperformed a supervisor, whose drop the authors trace to the "translation" the supervisor does of sub-agent replies.

## Sources
- sources/web/langchain-com-blog-benchmarking-multi-agent-architectures.md: vendor blog, 100 examples from one domain plus synthetic distractor domains, no intervals; a set of supervisor fixes, among them a forward_message tool that passes a sub-agent reply through, together gave a nearly 50% increase (gain credited to all fixes)

## History
- 2026-11-24 b185: created from LangChain's multi-agent architecture benchmark
