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
- notes/items/docs-github-com-en-account-and-profile-how-tos-email-preferences-blocking-comman.md: the same repo counted earlier, 4,081 of 4,167 commits; the scanner reads changed blobs and paths only; 79 message hits unverified as leaks
- notes/items/gh-awslabs-git-secrets.md: in the same repo, 2 of 4,175 commit messages on main contain a home folder path the content scanner never read

## History
- 2026-11-16 b7: created from the Aident post on agent git identity
- 2026-11-16 b9: Sources line from the GitHub email push-block note
- 2026-11-16 b9: Sources line from the git-secrets note
