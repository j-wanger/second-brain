---
name: Offered many search tools, agents mostly read files and keyword-searched
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: evidence+}
---
Across 910 runs offered 13-14 code-search tools, agents called read file 8,605 times and keyword search 7,993, against list files 2,449, semantic search 997 and deep search about 0.006 per run.

## Sources
- notes/items/sourcegraph-com-blog-why-coding-agents-fail-large-codebases.md: CodeScaleBench technical report 11.10; usage, not outcome, with no per-tool outcome split

## History
- 2026-11-16 b63: created from Sourcegraph's large-codebase post
- 2026-11-18 b157: Sources line from the CodeScaleBench repo study; statement unchanged
- 2026-11-18 f-b157: verifier b157 (log 20882): CodeScaleBench repo line removed: the blog-note line already cites report section 11.10, the same tool-usage counts; the removed line's limit (one model, one preamble version) remains in the source note; statement unchanged
