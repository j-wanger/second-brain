---
name: A long headless agent run was almost all cache-read input
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
One sampled 160-turn headless run on a single library module took 791756 ms and cost about 11 dollars, with 4943916 cache-read input tokens against 332 uncached input tokens and 23638 output tokens.

## Sources
- sources/repos/mmaaz-git__agentic-pbt.md: paper/results/numpy/logs/claude_call_0d484284.json; one run log; no aggregate given

## History
- 2026-11-18 b142: created from the agentic-pbt repo study
