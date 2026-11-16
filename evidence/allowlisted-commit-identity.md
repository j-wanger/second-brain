---
name: Pin the commit identity and reject any other
aliases: [useConfigOnly, identity guard]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Set a repo-local noreply identity with useConfigOnly so Git refuses to guess, and a short hook that reads the effective author and committer and rejects anything but one approved address, printing a fixed message.

## Sources
- notes/items/aident-ai-blog-stop-claude-code-using-personal-git-email.md: on git 2.50.1 a pre-commit hook saw both -c user.email and --author overrides; useConfigOnly failed a commit with no configured email; a linked worktree inherited both settings; proposed for agent run containers as a fixed synthetic identity (untested)
- notes/items/docs-github-com-en-account-and-profile-how-tos-email-preferences-blocking-comman.md: set first, before any metadata check, since commits still carrying the guessed address would make the check block every push (unmeasured)

## History
- 2026-11-16 b7: created from the Aident post on agent git identity
- 2026-11-16 b9: Sources line from the GitHub email push-block note
