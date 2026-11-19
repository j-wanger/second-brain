---
name: Changing text in the system prompt broke prompt caching
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
A changing heartbeat string in the system prompt gave 21% prompt-cache hits, against 90% when sent as a tail message; the first call after compaction hit 26% against 83% normally.

## Sources
- notes/items/gh-qin-sor-agent-context-lab.md: agent-context-lab run_cache_experiment.py; small samples, one provider
- sources/repos/Qin-sor__agent-context-lab.md: README cache experiments; the volatile arm's 21% is called an upper bound, since unchanged system heads and repeated heartbeats still hit; post-compaction 26% over 40 calls against 83% over 129

## History
- 2026-11-16 b32: created from agent-context-lab
- 2026-11-17 b102: Sources line from the agent-context-lab repo note (sources/repos path)
- 2026-11-19 b169: moved from keep-loaded-context-small to stable-prefix-for-cache (consolidation): volatile text in the prefix vs at the tail, measured in cache hits
