---
name: Reserve a blocking deny for high-risk agent actions
aliases: [hard deny reserved, retry fatigue]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: advise-not-gate-quality-checks, type: contrasts, why: "shared: when a check on an agent's action should block; differs: that one never blocks quality checks, this one blocks only high-risk actions and flags or pauses the rest"}
  - {to: fixed-boundary-over-approvals, type: contrasts, why: "that one replaces per-action gates with a boundary; this one keeps a per-action gate and limits when it blocks"}
---
A per-action gate should block an agent's action only when the risk is high, with a reason the agent can revise toward; blocking routine actions trades approval fatigue for retry fatigue.

## Implementations
- sources/repos/tanjalshukla__HedwigCLI.md: hard deny with a reason is kept for high-risk edits to existing files and never used on new files, since the agent has nothing smaller to revise toward (unmeasured)
- sources/repos/yunjeongiya__claude-code-workflow-kit.md: a pre-tool hook blocks git commit -a, git add -A and git add . with the reason and prints the explicit-file command to use instead (unmeasured)

## History
- 2026-11-18 f-b158: created (verifier b158, log 21015): Hedwig's per-action gate choosing when to block is not an instance of replacing approvals with a fixed boundary, and no idea covers reserving blocking for high-risk actions, which makes the outcome new; the line moved here from fixed-boundary-over-approvals
- 2026-11-18 b165: Implementations line from the claude-code-workflow-kit repo study; statement unchanged
