---
name: Offload a large tool result to a file, keeping a preview
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Write tool results over 20,000 tokens, and human messages over 50,000, to files, and replace them in context with a path plus a head-and-tail preview.

## Sources
- notes/items/gh-langchain-ai-deepagents.md: middleware/filesystem.py, a 4 chars per token estimate; binary content stored by SHA-256; unmeasured
- sources/repos/HKUDS__nanobot.md: helpers.py writes tool results over 16,000 characters to a per-session file and keeps the path plus a head-and-tail preview; unmeasured
- sources/repos/OpenHands__software-agent-sdk.md: truncate.py saves clipped output to a hash-named file and the notice gives its path and the line where the cut starts; unmeasured
- sources/repos/THU-Agent__continual-harness-evolution.md: an evolver middleware cuts tool output over 10000 characters to head and tail and saves the full text to a file; unmeasured

## History
- 2026-11-16 b60: created from the Deep Agents repo study
- 2026-11-17 b94: Sources line from the nanobot repo note
- 2026-11-17 b101: Sources line from the OpenHands software agent SDK
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
