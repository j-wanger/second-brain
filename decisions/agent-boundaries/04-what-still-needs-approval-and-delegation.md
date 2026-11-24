---
id: agent-boundaries/4
theme: agent-boundaries
question: What still needs approval, and delegation
status: proposed
ideas:
- agent-drafts-own-boundary-change
- authorize-tool-calls-as-a-set
- block-only-high-risk-actions
- consent-names-the-dangerous-step
- delegation-never-raises-authority
- least-privilege-covers-use
- scope-permission-wording
---
**Default:** where a per-action gate remains, block only high-risk actions, with a reason the agent can revise toward [[block-only-high-risk-actions]]. State exactly which actions need approval [[scope-permission-wording]]. Consent counts only if it names what makes the action dangerous [[consent-names-the-dangerous-step]]. Authorize jointly harmful calls as a set [[authorize-tool-calls-as-a-set]]; least privilege covers use, not only possession [[least-privilege-covers-use]]. To widen the boundary, the agent drafts the narrowest change, approved outside its reach [[agent-drafts-own-boundary-change]]; a delegate never gets more authority than its delegator [[delegation-never-raises-authority]].
**Why:** blocking routine actions trades approval fatigue for retry fatigue, and vague wording seeds guesses that the agent's summaries can harden into rules [[invented-rules-predate-summary]].
**Changes when:** the change is cheap and similar to others inside granted authority; then anomaly-only review applies [[review-only-the-anomalies]]. A dangerous action never moves there.

## History
- 2026-11-23: extracted verbatim from themes/agent-boundaries.md section 4; ideas placed by the principles dry run (review/principles/)
