---
name: Reserve a blocking deny for high-risk agent actions
aliases: [hard deny reserved, retry fatigue]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: advise-not-gate-quality-checks, type: contrasts, why: "shared: when a check on an agent's action should block; differs: that one keeps unvalidated quality signals advisory, this one blocks only high-risk actions and flags or pauses the rest"}
  - {to: fixed-boundary-over-approvals, type: contrasts, why: "that one replaces per-action gates with a boundary; this one keeps a per-action gate and limits when it blocks"}
---
A per-action gate should block an agent's action only when the risk is high, with a reason the agent can revise toward; blocking routine actions trades approval fatigue for retry fatigue.

## Implementations
- sources/repos/tanjalshukla__HedwigCLI.md: hard deny with a reason is kept for high-risk edits to existing files and never used on new files, since the agent has nothing smaller to revise toward (unmeasured)

## History
- 2026-11-18 f-b158: created (verifier b158, log 21015): Hedwig's per-action gate choosing when to block is not an instance of replacing approvals with a fixed boundary, and no idea covers reserving blocking for high-risk actions, which makes the outcome new; the line moved here from fixed-boundary-over-approvals
- 2026-11-18 b165: Implementations line from the claude-code-workflow-kit repo study; statement unchanged
- 2026-11-18 f-b165: workflow-kit line removed (verifier b165, log 21788): the hook is a block whose message names the way out, not an instance of blocking only high-risk actions; block-reason-names-the-way-out has no room under its 150-word cap, so the line is held in the log for an owner ruling; statement unchanged
- 2026-11-22 b176: async-risk-reviewer-escalates-to-blocking attached as technique: second independent source sources/repos/openai__codex.md (second-source pass)
- 2026-11-26 verification closeout: metadata aligned with the approved verification/6 (review/verification-6-metadata-2026-11-26.json): relation why (to advise-not-gate-quality-checks)
