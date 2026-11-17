---
name: Keep run records in a separate store keyed by commit
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Write agent process records (review briefs, logs) to a separate private records repository keyed by an ID the code repository already has, such as commit SHA plus task name, instead of committing them beside the code.

## Sources
- notes/items/public-inbox-org-readme-html.md: proposed by analogy with public-inbox, where git holds the archive and every index is rebuilt from it; effect unmeasured
- notes/items/radicle-xyz-guides-protocol.md: records in custom refs of a public repository stay in its object store, public to anyone who fetches; rewritten-away commits stay reachable by SHA, so keeping text out is cheaper than purging (inferred)
- notes/items/seroter-com-2026-07-22-how-to-share-agentic-coding-artifacts-with-your-teammates.md: Entire CLI keeps transcripts in its own refs or a private repo, a trailer links each commit; a public repo exposes them
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: per-issue plans, repro tests, transcripts, handoffs, verdicts and cost go to an archive branch so pull request diffs stay code-only

## History
- 2026-11-16 b40: created from public-inbox
- 2026-11-16 b40: Sources line from Radicle's protocol guide
- 2026-11-16 b40: Sources line from Seroter's agent-artifact sharing post
- 2026-11-16 b52: Sources line from the Cockroach Labs pipeline post
