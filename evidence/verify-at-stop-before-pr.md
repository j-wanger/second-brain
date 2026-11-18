---
name: Run every relevant verifier at the agent's stop, before a PR opens
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
The harness runs every relevant verifier when the agent stops, before a pull request can open; any failure means no pull request.

## Sources
- notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md: Spotify's background coding agent, using the agent's stop hook
- notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md: a Stop hook runs the checks and exits 2 on failure, which blocks the stop and feeds stderr to the model
- notes/items/gh-humanlayer-humanlayer.md: stop-checks.sh runs quality and typecheck checks when the agent stops and blocks the stop on failure
- sources/repos/humanlayer__humanlayer.md: second study: stop-checks.sh blocks the stop with the check output; during a merge it instead tells the agent to keep resolving the merge

## History
- 2026-11-16 b11: created from Spotify's feedback-loops post
- 2026-11-16 b35: Sources line added from the Evil Martians agent-hooks post
- 2026-11-16 b57: Sources line from HumanLayer RPI
- 2026-11-17 b131: Sources line from the HumanLayer monorepo study
