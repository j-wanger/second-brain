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
- notes/items/gh-clirimajeti-codemyrules.md: codemyrules: fast tier after each edit, full tier at turn end, only errors on lines changed since HEAD, capped at 20 findings plus one footer; block once, then report to the user
- notes/items/gh-smixs-code-quality.md: baseline snapshot of old findings; only new findings on changed lines reported

## History
- 2026-11-16 b5: created from agent-rules-bench
- 2026-11-16 b5: Sources line from Abide; statement unchanged
- 2026-11-16 b11: Sources line from the Google static analysis study
- 2026-11-16 b14: Sources line from codemyrules; statement unchanged
- 2026-11-16 b15: Sources line from smixs/code-quality
