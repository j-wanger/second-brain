---
name: Check only the lines the agent changed
aliases: [changed-line filter]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Check the rule on every edit and at stop, keeping only findings on lines the agent added (diff against HEAD plus untracked files), so old failures do not block it. Feed findings back once; a second stop passes.

## Sources
- notes/items/gh-clirimajeti-agent-rules-bench.md: tool_result lints each edited file; a settle hook lints the turn's edits and continues once
- notes/items/gh-coldteadotai-abide.md: Abide snapshots the tree at turn start, diffs at stop (shell writes included), allows two stop checks per turn and never re-blocks an unchanged diff
- notes/items/doi-org-10-1145-3188720.md: code-review findings show only on changed lines by default, while compile-time checks still run everywhere
- notes/items/gh-clirimajeti-codemyrules.md: fast tier per edit, full tier at turn end, errors only on lines changed since HEAD, 20-finding cap; block once, then report
- notes/items/gh-smixs-code-quality.md: baseline snapshot of old findings; only new findings on changed lines reported
- notes/items/gh-prateekmedia-pi-hooks.md: whole-file diagnostics invite off-brief edits (avoid)
- sources/repos/clirimajeti__agent-rules-bench.md: the bench's hook copy: PostToolUse lints changed lines of the edited file and exits 2; Stop lints the turn's files and blocks once unless stop_hook_active
- sources/repos/clirimajeti__codemyrules.md: Stop hook lints the turn's edited files, keeps errors on lines changed since HEAD, blocks once, then reports what still fails to the user
- sources/repos/coldteadotai__abide.md: turn rules judge the diff from a turn-start snapshot, shell changes included; a rule blocks a file at most 2 times per turn and an unchanged diff after a block is not re-blocked

## History
- 2026-11-16 b5: created from agent-rules-bench
- 2026-11-16 b5: Sources line from Abide; statement unchanged
- 2026-11-16 b11: Sources line from the Google static analysis study
- 2026-11-16 b14: Sources line from codemyrules; statement unchanged
- 2026-11-16 b15: Sources line from smixs/code-quality
- 2026-11-16 b38: Sources line from aislop
- 2026-11-16 f-b38: aislop Sources line removed (verifier b38, log 5252): aislop rescans whole touched files against a score baseline, not only added lines; its scoped scan is already scoped-hook-scan-capped-feedback
- 2026-11-16 b46: Sources line from pi-hooks
- 2026-11-17 b119: Sources line from the agent-rules-bench repo study; statement unchanged
- 2026-11-17 b119: Sources line from the codemyrules repo study; statement unchanged
- 2026-11-17 b119: Sources line from the Abide repo study; statement unchanged
