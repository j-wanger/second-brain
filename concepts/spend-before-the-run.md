---
name: Choose continuation, reset or restart from evidence
aliases: [continue over restart, no kill-and-restart]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: retry-only-on-the-cause, type: overlaps, why: "shared: a restart can cost more than the failure it answers; differs: this is about choosing continuation, reset or restart from evidence, not retrying a failed step"}
  - {to: limits-outside-the-agent, type: bounds, why: "a hard cap still holds; this says a prediction alone does not prove restarting helps inside that cap"}
  - {to: match-compute-to-difficulty, type: overlaps, why: "shared: how a fixed budget is spent moves the result; differs: that idea chooses how extra inference compute is spent by what earns its cost"}
---
Decide whether a live run continues, resets or restarts from evidence of what happened, its valid state and cost, within the hard cap. A prediction alone does not prove restarting helps; a cold restart can lose useful exploration and budget.

## Implementations
- notes/items/arxiv-org-abs-2610-35971.md: plain continuation is compared with learned and matched-random kill-and-restart under a shared token cap; the authors point to state-preserving recovery (keeping edits and test output) as what works (unmeasured)
- notes/items/arxiv-org-abs-2610-35971.md: set the budget or model before launch from task signals rather than stopping mid-run (unmeasured; the supporting scaffold figure was lost in the note's extraction)
- notes/items/gh-championswimmer-pi-subagent-manager.md: interrupted child agents come back paused, never auto-restarted, and report-only timeouts wake the parent without killing the child (unmeasured)
- notes/items/nullprogram-com-blog-2026-10-31.md: when a response breaks after text has streamed, Prospero keeps the partial text and tells the agent to continue (unmeasured)
- notes/items/anthropic-com-engineering-multi-agent-research-system.md: errors compound in stateful agent runs, so a failed run resumes from a checkpoint instead of restarting (unmeasured)
- sources/repos/NousResearch__hermes-agent.md: a 300 s, later 600 s, wall-clock cap on sub-agents was dropped as it killed busy children mid-task; an idle child is warned once, at about 80% of its idle window, to return its summary (unmeasured)

## History
- 2026-11-16 b10: created from the continue-or-restart paper; wasted-model-calls is the closest hub
- 2026-11-16 f-b10: statement narrowed to the measured half (continuation beat kill-and-restart in 216 of 224 configurations); pre-launch routing from task signals moved to an unmeasured Implementations line (verifier b10: its figure was lost)
- 2026-11-16 b13: one-restoration-tripled-recovery (evidence+) attached from ImpasseBench; statement unchanged
- 2026-11-16 b14: refined with pi-subagent-manager; statement unchanged
- 2026-11-16 f-b13: one-restoration-tripled-recovery detached (verifier b13: no cold-restart arm in the source, so it does not test the statement); statement unchanged
- 2026-11-16 b16: overlaps relation to match-compute-to-difficulty (Snell et al. on test-time compute); statement unchanged
- 2026-11-16 b20: stall-watchdog-killed-or-hung (evidence+) attached from the agent stall-watchdog issue; statement unchanged
- 2026-11-16 b24: refined with Prospero; statement unchanged
- 2026-11-16 b41: refined with Anthropic's multi-agent research post; statement unchanged
- 2026-11-16 b51: prefix-monitor-confirms-not-foresees (evidence+) attached from Failure as a Process; statement unchanged
- 2026-11-16 b51: refined with Fail-Fast, Restart-Smart; two findings and two techniques attached; statement unchanged
- 2026-11-16 f-b51: Fail-Fast, Restart-Smart Implementations line removed (verifier b51, log 7749): the technique opt-in-diff-overlay-restart already carries it; statement unchanged
- 2026-11-16 b67: refined with StopLoss; statement unchanged
- 2026-11-17 f-b67: StopLoss line moved to early-stop-pays-above-break-even (verifier b67, log 10509), and self-called-impossible-stop-replayed, stop-monitor-caught-few-failures and stop-threshold-did-not-transfer detached (verifier b67, logs 10500, 10512, 10514): no cold-restart arm, so they do not test this statement; statement unchanged
- 2026-11-17 b75: evidence attached from the agent-trace automata paper; statement unchanged
- 2026-11-17 f-b75: most-agent-failures-sudden detached (verifier b75, log 11554): it has no continue-versus-restart arm; statement unchanged
- 2026-11-17 b118: refined with the pi-subagent-manager repo study; statement unchanged
- 2026-11-17 f-b118: pi-subagent-manager repo line removed (verifier b118: the b14 note line already records the same report-only timeouts); statement unchanged
- 2026-11-23 b181: refined with the Hermes Agent repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to retry-only-on-the-cause); relation why (to limits-outside-the-agent); relation why (to match-compute-to-difficulty)
- 2026-11-26 p: owner accepted proposal spend-before-the-run@he-walkthrough-2026-11-26; statement replaced
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-4-idea-rewordings-2026-11-26.md) after the signed rewording was accepted and pulled (33b07141)
