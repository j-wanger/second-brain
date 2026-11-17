---
name: Scan exactly the pushed range in a pre-push hook, failing closed
aliases: [pre-push leak hook]
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
For each ref line on the hook's stdin, skip deletes, scan from the merge-base of the remote and local commits (so force-pushes after a rebase stay covered), and block the push on any non-zero scanner exit.

## Sources
- notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md: planned, not yet built; a non-zero exit aborts the whole push
- notes/items/docs-github-com-en-account-and-profile-how-tos-email-preferences-blocking-comman.md: scan the pushed range only, never all history, or old already-public commits block every push (unmeasured)
- notes/items/gh-evilmartians-lefthook-issues-1612.md: read every stdin line, require the remote arguments so a hand run does not hang, skip deletes, scan new refs from the remote main; any hit, skip or error exits nonzero (unmeasured)
- notes/items/gh-evilmartians-lefthook.md: the note's plan: read each stdin ref line, scan from the remote sha (or main when it is zero) to the local sha, skip deletes (inferred)
- notes/items/gh-thoughtworks-talisman.md: the note's proposed fix: loop over every ref line, skip deletes (a proposal)
- notes/items/gh-git-bug-git-bug.md: inferred plan

## History
- 2026-11-16 b7: created from the Git hook frameworks comparison
- 2026-11-16 b9: Sources line from the GitHub email push-block note
- 2026-11-16 b9: Sources line from lefthook #1612
- 2026-11-16 b45: Sources line from the lefthook study
- 2026-11-16 f-b47: Sources line from Talisman (verifier b47, log 7002: logged but never written)
- 2026-11-17 b72: Sources line from git-bug
