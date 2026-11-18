---
name: Compact and retry once on a context-length error
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Wrap the model provider so a context-length-exceeded error compacts the history into one summary message and retries the same request once.

## Sources
- sources/repos/aaif-goose__goose.md: goose-context-management provider.rs; unmeasured
- sources/repos/langchain-ai__deepagents.md: summarization.py; a recognized provider context error triggers summarization and offload of large trailing tool results, then at most one smaller retry; irreducible input raises a terminal error; unmeasured
- sources/repos/stanford-iris-lab__meta-harness-tbench2-artifact.md: agent.py unwinds messages to free 4000 tokens and summarizes for a handoff; if summarizing fails, it falls back to the original instruction plus the last 1000 characters of the screen (unmeasured)

## History
- 2026-11-17 b109: created from the goose repo study
- 2026-11-18 b137: Sources line from the deepagents repo study
- 2026-11-18 b157: Sources line from the meta-harness Terminal-Bench 2 artifact repo study; statement unchanged
