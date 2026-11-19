---
name: Offload a large tool result to a file, keeping a preview
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Write tool results over a size threshold, such as 20,000 tokens, and human messages over 50,000, to files, and replace them in context with a path plus a size or head-and-tail preview.

## Sources
- notes/items/gh-langchain-ai-deepagents.md: middleware/filesystem.py, a 4 chars per token estimate; binary content stored by SHA-256; unmeasured
- sources/repos/HKUDS__nanobot.md: helpers.py writes tool results over 16,000 characters to a per-session file and keeps the path plus a head-and-tail preview; unmeasured
- sources/repos/OpenHands__software-agent-sdk.md: truncate.py saves clipped output to a hash-named file and the notice gives its path and the line where the cut starts; unmeasured
- sources/repos/THU-Agent__continual-harness-evolution.md: an evolver middleware cuts tool output over 10000 characters to head and tail and saves the full text to a file; unmeasured
- sources/repos/aaif-goose__goose.md: large_response_handler.rs; text over 200_000 characters goes to a temp file, and the context gets its size and path to search with other tools
- sources/repos/earendil-works__pi.md: 2000-line/50KB cut; file named
- sources/repos/kenneth-ge__opencode-context-engineering.md: truncate.ts writes output over 2000 lines or 50 KB to a truncation directory kept 7 days, with a preview and a hint to grep or delegate the file to a subagent
- sources/repos/kirodotdev__KiroCrew.md: an MCP gateway writes tool-result text over 256 KiB to a file and keeps its first 16 KiB inline with a marker naming the full size and the path to read with head, grep or jq
- sources/repos/langchain-ai__deepagents.md: filesystem.py evicts results over 20000 tokens to a backend file with a preview and path; ls, glob, grep and read_file are exempt, since oversize output there means the query should narrow; unmeasured
- sources/repos/omnara-ai__omnara.md: tool results over 50 KiB become an artifact; the model gets its path, an 8 KiB preview, size, type and truncated:true, and searches or pages it with storage tools
- sources/repos/pydantic__pydantic-ai.md: returns of 10,000 characters or more spill to a stored handle with a shape sketch and head-and-tail preview; a bounded read tool pages back; unmeasured
- sources/repos/sjarmak__engineering-reliable-coding-agents.md: bulk output goes to run-scoped artifacts behind a costed pointer; the model picks tail, search, range or full load, and a failed write must not be reported as preserved (unmeasured)
- sources/repos/skeeto__prospero.md: src/tools.cpp spills shell output to a session file (up to 1 GiB) and shows a 20 KiB head and 30 KiB tail with the omitted byte count and the file path; unmeasured

## History
- 2026-11-16 b60: created from the Deep Agents repo study
- 2026-11-17 b94: Sources line from the nanobot repo note
- 2026-11-17 b101: Sources line from the OpenHands software agent SDK
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
- 2026-11-17 b109: Sources line from the goose repo study; statement widened to a size threshold and a size or preview
- 2026-11-17 b118: Sources line from the AHE repo study; statement unchanged
- 2026-11-17 b122: Sources line from the pi repo note
- 2026-11-17 f-b118: AHE repo Sources line removed (verifier b118: the THU-Agent line already cites a vendored copy of the same middleware)
- 2026-11-17 m-b119: merge repair: the AHE repo Sources line f-b118 removed, restored by the union merge, removed again; statement unchanged
- 2026-11-17 m-b119: merge repair: with the AHE line gone again the b122 pi line became the sixth counted Sources line (168 words, cap 150); that same-round line cut to its numbers and the named file, full wording in the b122 log; statement unchanged
- 2026-11-18 b135: Sources line from the opencode-context-engineering repo study; statement unchanged
- 2026-11-18 b135: Sources line from the KiroCrew repo study; statement unchanged
- 2026-11-18 b137: Sources line from the deepagents repo study
- 2026-11-18 b145: Sources line from the Omnara repo study; statement unchanged
- 2026-11-18 b150: Sources line from the Pydantic AI repo study; statement unchanged
- 2026-11-18 b155: Sources line from the engineering-reliable-coding-agents repo study
- 2026-11-18 b156: Sources line from the Prospero repo study
- 2026-11-18 f-b137: langchain-ai__deepagents line removed (verifier b137, log 18739): the deepagents note line already cites the same filesystem.py eviction
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): per-call tool output behind a file pointer
- 2026-11-19 f-b169: verifier b169 (log 22797): moved from tool-interface-is-context to reduce-bulky-input-before-the-model-reads-it (technique): middleware reducing any large result before the model reads it
