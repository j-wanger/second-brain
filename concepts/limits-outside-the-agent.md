---
name: Enforce spend and stop limits outside the agent
aliases: [external spend cap, supervisor stop]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
  - {to: independent-verifier, type: supports, why: "the agent does not decide its own limits, as the maker does not judge its own work"}
---
An agent that can schedule its own next task needs its budget and stop switch held by something it cannot change. Otherwise spend is open-ended.

## Implementations

- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros free evolution queues its own next cycle; the external spend cap and supervisor-level stop are what bound it
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: every model call goes through a proxy holding per-run and global dollar caps, and agents run in sandboxes
- notes/items/simonwillison-net-2026-oct-3-default-hard-budget-caps.md: agents that write and run code calling paid APIs unattended need a hard cap that returns errors, not a warning email (unmeasured)
- notes/items/docs-github-com-en-actions-how-tos-manage-workflow-runs-re-run-workflows-and-job.md: a re-run cap is enforced by the tool reading the attempt counter, not by asking the agent; otherwise a run can be re-run until green and the first failure leaves no trace (inferred from code, no case observed)
- notes/items/arxiv-org-abs-2601-14470.md: cap a checker-to-builder refinement loop's rounds and read its exit signal from the checker's own output (unmeasured)
- notes/items/gh-anthropics-claude-code-issues-75036.md: external heartbeat
- notes/items/geminicli-com-docs-hooks-reference.md: own retry count
- notes/items/aider-chat-docs-usage-lint-test-html.md: one fix budget per run, inferred
- +14 more like these: notes/items/anthropic-com-engineering-building-effective-agents.md (iteration cap; its cookbook loop has none, avoid); notes/items/code-claude-com-docs-en-scheduled-tasks.md (self-scheduled tasks capped, unmeasured); notes/items/gh-jkeskikangas-pi-verified-goal.md (harness caps, then tools blocked); notes/items/stripe-dev-blog-minions-stripes-one-shot-end-to-end-coding-agents.md (fix loop capped at two CI rounds, then a human, unmeasured); notes/items/gh-nicobailon-pi-subagents.md (runner-held spawn budget, 64 children per run tree, unmeasured); notes/items/arxiv-org-abs-2509-09853.md (stall signal, unmeasured); notes/items/gh-icyaaaww-dsh-soul.md (call caps per episode and day); notes/items/gh-maximerobeyns-self-improving-coding-agent.md; notes/items/gh-gastownhall-gastown.md; notes/items/harnesstax-github-io.md; notes/items/arxiv-org-abs-2608-02464.md (stop prompt failed; unmeasured); notes/items/code-claude-com-docs-en-goal.md (a text turn limit is no bound); notes/items/gh-openai-codex-issues-24948.md (growth cap, unmeasured); notes/items/gh-prime-radiant-inc-shepherd-pr.md (round checkpoint held only in skill text; avoid)
- +2 more from lanes b39-b42 (listed without their own line): notes/items/kiro-dev-blog-software-factory-1000-prs.md (unmeasured); notes/items/arxiv-org-abs-2503-18666.md
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: the reference loop holds turn and token budgets, a batch cap, a required write gate, and a verifier allowing one retry before withholding the answer
- notes/items/cursor-com-blog-scaling-agents.md: AGENTS.md tells agents to run every command under timeout -k through a wrapper; an instruction rule, not a limit held outside the agent (the case to avoid)
- notes/items/gh-electric-dragon-80000v-pi-cowboy.md: pi-cowboy has no watchdog, turn limit or liveness probe by design, since a person watches the panes; unattended, a hung run never ends (avoid)
- notes/items/gh-mariomagdy-foreman.md: three failed gate rounds stop the loop, a rule held only in skill text the orchestrator reads (the case to avoid, unmeasured)
- notes/items/gh-prateekmedia-pi-hooks.md: a diagnostics hook re-wakes the agent after every run that touched a file, with no loop cap (the case to avoid; inferred from code)
- notes/items/humanlayer-dev-blog-writing-a-good-claude-md.md: an exit-2 Stop hook on a check that stays red, with no loop guard, can trap the agent (inferred; the case to avoid)
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: a 420-line prompt with no script tells the agent it is the orchestration loop; polling cadence and stop rules belong in a script (the case to avoid)
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: a scheduled supervisor reruns stuck stages every 30 minutes, and a separate role locks down the workflow if main breaks (unmeasured)
- notes/items/ghuntley-com-ralph.md: a supervisor outside the agent restarts its pane on context-limit, JSON-parse or shutdown log strings, and after 120 s of log silence, which also fires on a quiet test run (silence trigger is the case to avoid; unmeasured)
- notes/items/cognition-com-blog-multi-agents-working.md: bot-to-bot autofix can loop forever; the guards are an allowlist and a per-PR spend limit, not judgment (unmeasured)
- notes/items/gh-sisyphuslabs-dori-superagent.md: the loop caps lanes at 3 and starts at 2, refuses to start when load exceeds core count or free memory is under 10%, and turns an item lost twice into a question for the person
- notes/items/anthropic-com-engineering-managed-agents.md: a session can carry a hard cost budget set by the caller; at the limit it goes idle with stop reason budget_reached (unmeasured)
- notes/items/gh-anthropics-claude-code-issues-92264.md: a parked worker runs no timers and holds notifications, so a park defeats a timer wake and a notification wake together; the wake must live outside that process (inferred)
- notes/items/arxiv-org-abs-2606-00198.md: BAGEN finds models' own finish estimates optimistic and late to recognise failure, so the note rests stop decisions on a deterministic cap or independent judge unless a false-abort rate is measured (inferred)
- notes/items/gh-e2b-dev-e2b.md: E2B sets a hard sandbox lifetime at create time, capped by plan, rather than a watchdog added later, which bounds a stuck agent run (unmeasured)

## History
- 2026-11-15 b3: created from Ouroboros
- 2026-11-16 s2: hub review v2 applied (signed off): hub agent-changes-what-steers-it
- 2026-11-16 b6: refined with the textbook-baselines study; statement unchanged
- 2026-11-16 b6: refined with Willison's budget-caps post; statement unchanged; hard-cap-by-default attached
- 2026-11-16 b7: refined with the scheduled-tasks docs; statement unchanged
- 2026-11-16 b7: refined with the GitHub re-run docs; statement unchanged; a retry cap held by the tool
- 2026-11-16 b7: refined with Stripe's Minions posts; statement unchanged
- 2026-11-16 f-b7: primary hub moved to agent-oversteps-its-limits (promoted f-b7, verifier b7); old primary agent-changes-what-steers-it kept as also
- 2026-11-16 b9: failing-runs-spend-more, agents-cannot-predict-own-cost (evidence+) and same-file-repeat-stuck-signal (technique) attached from the agent token consumption paper; statement unchanged
- 2026-11-16 b11: refined with Tokenomics; statement unchanged
- 2026-11-16 b12: off-machine-dead-mans-switch (technique) attached; statement unchanged
- 2026-11-16 b12: refined with aider's lint and test loop; statement unchanged
- 2026-11-16 b12: refined with Building effective agents; aider line moved into a counted tail; statement unchanged
- 2026-11-16 b13: blocker-monitor-ticket-template (technique) attached from ImpasseBench; statement unchanged
- 2026-11-16 b13: refined with the Gemini CLI hooks reference (counted line); retry-flag-never-set (evidence+) attached; statement unchanged
- 2026-11-16 b14: uncapped-stop-guard-looped (evidence+) attached from Taskmaster; statement unchanged
- 2026-11-16 b14: block-stop-once-by-host-flag (technique) attached from claudekit; statement unchanged
- 2026-11-16 b14: refined with pi-verified-goal (counted line); scheduled-tasks line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: refined with pi-subagents (counted line); Stripe line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: stamp-attempt-of-budget (technique) attached from Pydantic AI; statement unchanged
- 2026-11-16 f-b13: blocker-monitor-ticket-template detached and moved to enforce-advice-at-action-points (verifier b13); statement unchanged
- 2026-11-16 b15: turn-limit-wrap-up-then-abort (technique) attached from tintinweb/pi-subagents; statement unchanged
- 2026-11-16 b16: refined with SWE-Effi; statement unchanged
- 2026-11-16 b18: forecast-then-admit-budget (technique) attached from FrugalEvo; statement unchanged
- 2026-11-16 b20: refined with the agent stall-watchdog issue; stall-watchdog-killed-or-hung (evidence+) and Sources line on multi-source-liveness; aider parenthetical shortened to fit; statement unchanged
- 2026-11-16 b21: refined with dsh-soul (counted line); statement unchanged
- 2026-11-16 b22: refined with SICA (counted line); statement unchanged
- 2026-11-16 b23: kill-the-tree-while-the-child-lives (technique) attached from execa; statement unchanged
- 2026-11-16 b24: zero-shot-agent-loops-often (evidence+) attached from SWE-Gym; statement unchanged
- 2026-11-16 b24: no-unbounded-waits-unattended (technique) attached from Prospero; statement unchanged
- 2026-11-16 b30: turn-budget-from-successes (technique) attached from TokenEconomizer; statement unchanged
- 2026-11-16 b31: refined with Gas Town (counted line); statement unchanged
- 2026-11-16 b32: refined with HarnessTax (counted line); statement unchanged
- 2026-11-16 b33: refined with the agent failure detection paper (counted line; two tail glosses shortened for room); tool-error-circuit-breaker attached; statement unchanged
- 2026-11-16 b34: Implementations line from the /goal docs (counted in the overflow); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b36: watchdog-from-agent-events (technique) attached from pi-subagents-lite; statement unchanged
- 2026-11-16 b36: last-round-offers-only-output-and-done and tool-failure-streak-escalation (technique) attached from the ocr repo; statement unchanged
- 2026-11-16 b36: timeout-as-normal-result (technique) attached from Codeman; statement unchanged
- 2026-11-16 b38: refined with the Codex session-log growth issue (counted line); unbounded-compaction-retries-filled-disk (evidence+) attached; statement unchanged
- 2026-11-16 b38: refined with shepherd-pr (counted line); statement unchanged
- 2026-11-16 b38: loop-guard-by-commit-title (technique) attached from protobuf's post-merge regeneration script; statement unchanged
- 2026-11-16 b39: refined with the KiroCrew post (counted line); statement unchanged
- 2026-11-16 b41: refined with AgentSpec; statement unchanged
- 2026-11-16 b40: retry-budget-then-escalate (technique) attached from Tian Pan's merge-queue post; statement unchanged
- 2026-11-16 f-b38: shepherd-pr counted entry marked the case to avoid (verifier b38, log 5181): a round cap held in skill text is held by instruction; ci-cancel-only-off-main-with-timeouts (technique) moved to retry-only-on-the-cause (f-b37, verifier b37 log 5129); statement unchanged
- 2026-11-16 f-b38: claude-code issue 75036, Gemini CLI hooks and aider counted entries written out as full lines with glosses unchanged, so the counted line sits past the first 8; count +17 to +14
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 3 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: refined with the fold-subagents kit; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code team's code review post; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code agent view docs; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code hooks reference; statement unchanged
- 2026-11-16 b43: refined with Cursor's scaling-agents post; statement unchanged
- 2026-11-16 b44: restated-claims-trigger-fresh-session attached from the reverify repo; statement unchanged
- 2026-11-16 b44: ranked-expiring-status-evidence (technique) attached from Agent of Empires; statement unchanged
- 2026-11-16 b44: fix-rounds-breed-next-findings (evidence+) and one-review-round-then-ship (technique) attached from Claude Code issue 78346; statement unchanged
- 2026-11-16 b44: standing-order-safeguards (technique) attached from agent-deck; statement unchanged
- 2026-11-16 b45: Implementations line from the pi-cowboy study; statement unchanged
- 2026-11-16 b46: refined with foreman; heartbeat-hang-limit-scaled-to-job (technique) attached; statement unchanged
- 2026-11-16 b46: refined with pi-hooks; statement unchanged
- 2026-11-16 b48: refined with HumanLayer's CLAUDE.md post; statement unchanged
- 2026-11-16 b48: refined with OpenHands' verification-stack post; statement unchanged
- 2026-11-16 f-b43: Cursor line marked as an instruction rule, the case to avoid (verifier b43, log 6334): the wrapper and timeout are rules in AGENTS.md the agent can skip; statement unchanged
- 2026-11-16 f-b46: foreman round-cap line marked as held only in skill text (verifier b46, log 6680); statement unchanged
- 2026-11-16 b52: refined with the Cockroach Labs pipeline post; review-loop-round-cap attached; statement unchanged
- 2026-11-16 b52: refined with Cognition's multi-agents-working post; statement unchanged
- 2026-11-16 b54: allow-reuse-nudge-mediator (technique) attached from Ledger; statement unchanged
- 2026-11-16 b54: hashed-trace-stall-ladder (technique) attached from Same Model, Different Harness; statement unchanged
- 2026-11-16 b54: stuck-detector-equality-patterns and nudge-once-then-stop (technique) attached from the OpenHands Software Agent SDK; statement unchanged
- 2026-11-16 f-b47: refined with dori-superagent (verifier b47, log 6993: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b53: reap-agent-processes-by-env-tag dropped (verifier b53, log 7968): process cleanup is not a budget or stop switch; statement unchanged
- 2026-11-16 b64: refined with Anthropic's Managed Agents post; statement unchanged
- 2026-11-16 b64: nag-then-stop-on-repeated-call (technique) attached from the CodeHealth token-cost study; statement unchanged
- 2026-11-16 b65: refined with the Claude Code idle-session park issue; statement unchanged
- 2026-11-16 f-b62: Ralph supervisor line, moved from the dropped technique restart-on-silence-or-context-errors (verifier b62, log 9597); statement unchanged
- 2026-11-16 b67: refined with BAGEN; statement unchanged
- 2026-11-16 b68: refined with E2B; statement unchanged
