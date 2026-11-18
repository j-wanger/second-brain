---
name: Pass every stop check once the host marks a repeat stop
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Every stop check passes while the host's stop-hook-active flag is set, so a stop block fires once and the agent's second stop goes through.

## Sources
- notes/items/gh-carlrannaberg-claudekit.md: base hook class in one toolkit; read, not run
- notes/items/gh-cyrusagents-cyrus.md: buildStopHook blocks the first stop on a dirty tree or unpushed commits with a reason; stop_hook_active lets the second through
- notes/items/gh-mictx-spec-harness.md: hooks/claude_stop_guard.py (30 s timeout) blocks only on unfinished tasks or an open decision; read, not run
- notes/items/gh-anthropics-claude-plugins-official.md: hookify's blocking stop rules have no stop_hook_active check, so they can loop (the case to avoid)
- notes/items/pydevtools-com-handbook-how-to-how-to-stop-ai-agents-from-bypassing-pre-commit-h.md: a Stop hook checks changed, staged and untracked files and returns failures with exit 2; a stop_hook_active guard allows one corrective attempt
- notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md: with the flag set, the wrapper still runs the checks but exits 0 whatever the result, so the agent gets exactly one forced retry
- notes/items/gh-mykytastel-repopilot.md: the stop hook reviews since a session baseline, blocks only for weakening signals, passes once the flag is set, and raises each signal once per session
- notes/items/gh-bekirefeoglu-proof-of-green.md: blocks once, so an agent that cannot get green can finish by saying why; the note: a nudge, not proof, since a second stop leaves untested code
- notes/items/gh-yujunzhou-tellonce.md: the first loop-guard layer allows the stop when stop_hook_active is true, since the agent is already continuing after a block
- sources/repos/BekirEfeoglu__proof-of-green.md: gate.cjs honours stop_hook_active, so an agent facing red or missing tests can finish by reporting honestly; internal errors allow the stop
- sources/repos/BloopAI__vibe-kanban.md: claude/client.rs blocks a stop while the worktree has uncommitted changes, giving a commit reminder and git status; approves once stop_hook_active is set
- sources/repos/MicTx__spec-harness.md: repo study of claude_stop_guard.py; silent when stop_hook_active is set, keeping one enforcement round per turn
- sources/repos/MykytaStel__repopilot.md: repo study of guard.sh; exits 2 with the weakening signals' file:line list, passes when stop_hook_active is true, and raises each signal once per snapshot
- sources/repos/cyrusagents__cyrus.md: RunnerConfigBuilder.ts blocks the first stop on uncommitted tracked changes or unpushed commits, asking for commit, push and PR; untracked files are ignored so they cannot wedge the session
- sources/repos/fallow-rs__fallow.md: check-comment-quality.mjs, a stop hook that blocks on narration comments in the diff, passes when stop_hook_active is true
- sources/repos/renovatebot__renovate.md: repo study of stop-check.ts: blocks a stop on a failed full check of files changed since the merge base, output cut to head and tail, and lets the next stop through
- sources/repos/scanaislop__aislop.md: repo study, the Stop hook blocks on a score drop against the session baseline and returns early when stop_hook_active is set
- sources/repos/skillberry-ai__cap-evolve.md: plugins/cap-evolve/hooks/require_green_check.py blocks the stop while the contract check is red or a regression marker exists, and relents once stop_hook_active is set

## History
- 2026-11-16 b14: created from claudekit
- 2026-11-16 b37: Sources line from spec-harness
- 2026-11-16 b35: Sources line added from the Evil Martians agent-hooks post
- 2026-11-16 m-b35: History blocks from two lanes joined after the union merge
- 2026-11-16 b44: Sources line added from proof-of-green
- 2026-11-16 b45: Sources line from the Cyrus study
- 2026-11-16 b46: Sources line from RepoPilot
- 2026-11-16 m-b43: body 162 after three lanes each added a Sources line; statement tightened and two redundant glosses trimmed (Evil Martians flag restatement, spec-harness timeout) instead of cutting this round's lane lines
- 2026-11-16 b48: Sources line added from the pydevtools pre-commit bypass guide
- 2026-11-16 f-b44: hookify Sources line added as the case to avoid (verifier b44, missed); statement unchanged
- 2026-11-16 f-m-b43: statement clause 'and the agent's second stop goes through' and the spec-harness 30-second timeout restored (verifier m-b43, log 6923): the trim dropped a stated number and a statement clause
- 2026-11-16 f-m-b43: to fit the 150-word cap after the restore, only restatements of the statement trimmed (verifier m-b43, log 6923): Cyrus 'stop_hook_active lets the second through' and RepoPilot 'passes once the flag is set'
- 2026-11-16 f-fix-b47: Cyrus and RepoPilot full glosses kept and the cap fitted by line order, not trimming (verifier fix-b47, log 7579)
- 2026-11-16 f-m-b47b: trimmed Cyrus and RepoPilot near-duplicate lines dropped (prefixes of the kept full lines; verifier m-b47b); proof-of-green and RepoPilot placed past the 6th Sources line; text otherwise unchanged
- 2026-11-16 f-b47: Sources line from tellonce (verifier b47, log 7048: logged but never written)
- 2026-11-17 b89: Sources line from the proof-of-green repo note
- 2026-11-17 b89: Sources line from the vibe-kanban repo note
- 2026-11-17 b99: Sources line from the spec-harness repo study
- 2026-11-17 b99: Sources line from the RepoPilot repo study
- 2026-11-17 b121: Sources line from the Cyrus repo study
- 2026-11-17 b125: Sources line added from the fallow repo study
- 2026-11-18 b152: Sources line from the Renovate repo study
- 2026-11-18 b154: Sources line from the aislop repo study; statement unchanged
- 2026-11-18 b156: Sources line from the cap-evolve repo study
