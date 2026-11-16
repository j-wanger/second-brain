---
name: A leak guard that reads only file content missed commit metadata
aliases: [scanner scope gap]
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence-}
---
A pre-publication leak scanner read only changed blobs and file names, never author, committer or message; 4,089 of 4,175 public commits carried a guessed machine identity past it.

## Sources
- notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md: note author's count on one repo, counts only, no addresses printed

## History
- 2026-11-16 b7: created from the Aident post on agent git identity
