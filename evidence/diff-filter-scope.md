---
name: Filter findings to the change at a chosen scope
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Filter findings to the change at a scope: added lines, any hunk line, any line of a changed file, or none; keep filtered ones for logging. Added-only hides breakage on untouched lines; type and test failures need a wider scope.

## Sources
- notes/items/gh-reviewdog-reviewdog.md: diff filter in one tool; the limit on added-only mode is the note's inference (a renamed function breaking a caller)
- notes/items/arxiv-org-abs-2501-15134.md: the authors say their function-level review has weak cross-file context, so failures from code outside the change need test selection and CI
- notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md: a changed-file runner cannot see failing tests outside the change, and a diff filter that drops deleted files hides what deletions break elsewhere
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: only added lines are checked, so old text never fires and a repository can adopt the check before cleaning old content

## History
- 2026-11-16 b14: created from reviewdog
- 2026-11-16 b32: Sources line added, from BitsAI-CR
- 2026-11-16 b35: Sources line added from the Evil Martians agent-hooks post
- 2026-11-16 f-b32: BitsAI-CR Sources line removed (verifier b32, log 4285): a reviewer's weak cross-file context is an input-context limit, not filtering findings to a diff scope
- 2026-11-16 b43: Sources line from ChromiumOS repohooks; statement unchanged
