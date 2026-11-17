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
- notes/items/radicle-xyz-guides-protocol.md: records in custom refs of a public repository stay in its object store, public to anyone who fetches; rewritten-away commits stay reachable by SHA, so keeping text out is cheaper than purging (inferred)
- notes/items/gh-git-bug-git-bug.md: custom git refs move records out of the tree but not out of a public remote's view, and hide them from text search and editors (inferred, untested)

## History
- 2026-11-16 b40: created from public-inbox
- 2026-11-16 b40: Sources line from Radicle's protocol guide
- 2026-11-16 b40: Sources line from Seroter's agent-artifact sharing post
- 2026-11-16 b52: Sources line from the Cockroach Labs pipeline post
- 2026-11-16 f-b52: CockroachDB Sources line removed (verifier b52, log 7924): an archive branch in the same repo with no stated key shares the topic, not the statement; moved to bound-durable-records
- 2026-11-16 b64: Sources line from the datalad run study
- 2026-11-16 b66: Sources line added from Machinist
- 2026-11-16 m-b63: Machinist Sources line removed after the merge put the body at 172 words (cap 150): its store is not keyed by commit, so it shares the topic, not the statement (as in f-b52); not re-placed
- 2026-11-17 f-b64: DataLad Sources line removed (verifier b64, log 9925): the note only rejects commit messages as a record store, sharing the topic, not the statement
- 2026-11-17 b72: Sources line from git-bug
