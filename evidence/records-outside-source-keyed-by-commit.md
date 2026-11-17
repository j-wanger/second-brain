---
name: Keep run records in a separate store keyed by commit
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
Write agent process records (review briefs, logs) to a separate private records repository keyed by an ID the code repository already has, such as commit SHA plus task name, instead of committing them beside the code.

## Sources

- notes/items/public-inbox-org-readme-html.md: proposed by analogy with public-inbox, where git holds the archive and every index is rebuilt from it; effect unmeasured
- notes/items/seroter-com-2026-07-22-how-to-share-agentic-coding-artifacts-with-your-teammates.md: Entire CLI keeps transcripts in its own refs or a private repo, a trailer links each commit; a public repo exposes them
- notes/items/docs-datalad-org-en-stable-generated-man-datalad-run-html.md: the note rejects commit messages as a record store: one leaked field means rewriting public history, and large records bloat the log (bloat inferred)
- notes/items/radicle-xyz-guides-protocol.md: records in custom refs of a public repository stay in its object store, public to anyone who fetches; rewritten-away commits stay reachable by SHA, so keeping text out is cheaper than purging (inferred)
## History
- 2026-11-16 b40: created from public-inbox
- 2026-11-16 b40: Sources line from Radicle's protocol guide
- 2026-11-16 b40: Sources line from Seroter's agent-artifact sharing post
- 2026-11-16 b52: Sources line from the Cockroach Labs pipeline post
- 2026-11-16 f-b52: CockroachDB Sources line removed (verifier b52, log 7924): an archive branch in the same repo with no stated key shares the topic, not the statement; moved to bound-durable-records
- 2026-11-16 b64: Sources line from the datalad run study
- 2026-11-16 b66: Sources line added from Machinist
- 2026-11-16 m-b63: Machinist Sources line removed after the merge put the body at 172 words (cap 150): its store is not keyed by commit, so it shares the topic, not the statement (as in f-b52); not re-placed
