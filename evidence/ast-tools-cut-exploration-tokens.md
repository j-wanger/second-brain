---
name: Structure-aware code tools used far fewer tokens than an exploring subagent
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
On 5 queries over one codebase, AST-based search, outline and unfold tools used 17.8x fewer tokens than a Grep, Glob and Read explore subagent for discovery and 19.4x fewer for targeted reads, returning full source 5/5 against 4/5.

## Sources
- sources/repos/thedotmack__claude-mem.md: docs/public/smart-explore-benchmark.mdx; one run each on Claude Opus 4.6, tool counts self-reported; the authors say the agent wins on cross-cutting questions

## History
- 2026-11-18 b159: created from the claude-mem repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): structure-aware tools vs grep/read tools for the same queries
