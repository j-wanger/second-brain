---
name: Adding semantic search to grep helped on large repos, once
aliases: [embeddings plus grep for code]
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
A vendor reported that semantic search added +12.5% offline accuracy and +2.6% code retention on repos of 1,000 or more files. The same vendor later retired it for grep, without published figures.

## Sources
- notes/items/forum-cursor-com-t-what-do-you-think-about-cursor-removing-the-codebase-indexing.md: Cursor's November 2025 semsearch post, cited in the thread; the 2026 reversal rests on "what we found in testing"
- notes/items/cursor-com-blog-semsearch.md: the primary posts: offline +12.5% average (6.5% to 23.5% by model, relative or absolute unstated) with grep in both arms; online same-model A/B +0.3% retention overall, +2.6% at 1,000+ files; no intervals

## History
- 2026-11-16 b7: created from the Cursor forum thread
- 2026-11-17 b81: Sources line from Cursor's semantic search posts; statement unchanged
