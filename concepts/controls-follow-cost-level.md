---
name: An action's cost level decides its controls; a rule outside the agent sets level A
aliases: [cost-of-error policy, cost levels A/B/C, risk tiers for agent actions]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: budget-risk-factors-per-task, type: overlaps, why: "shared: risk is graded before work runs and decides how it is handled; differs: that considers the risk factors one task combines when deciding its division and review, this maps the cost level of one action to its controls"}
  - {to: block-only-high-risk-actions, type: borrows_from, why: "keeping level A small: only high-risk actions block or wait for a person"}
  - {to: fixed-boundary-over-approvals, type: borrows_from, why: "keeping level A small: approvers stop reading when asked often"}
  - {to: guard-the-boundary-out-of-reach, type: borrows_from, why: "level A: the guard before an irreversible action sits out of the agent's reach"}
  - {to: consent-names-the-dangerous-step, type: borrows_from, why: "level A: the person consents to the named step, not to the outcome it serves"}
  - {to: remeasure-checker-on-change, type: borrows_from, why: "level B: the independent checker is re-measured when it changes and reassessed when its use or conditions change enough to affect validity"}
  - {to: review-only-the-anomalies, type: borrows_from, why: "human attention goes to exceptions and uncertain cases, while a reliable check clears routine ones within its coverage"}
  - {to: review-checks-correctness-not-need, type: borrows_from, why: "human attention goes to the premise at plan time, which review of the work may not check"}
  - {to: no-silent-failure, type: borrows_from, why: "silence is not a level: every level must signal its failures"}
---
Control an agent action by its cost level. Irreversible actions, so classed by a rule outside the agent, need consent naming the step and an out-of-reach guard; compounding ones an independent, re-measured check; reversible ones a default and measured outcome.

## Implementations
- sources/owner/2026-11-19-cost-of-error-policy.md: owner decision setting the A/B/C levels, level A kept small and assigned by a rule outside the agent, and trial priority as cost level times uncertainty
- sources/repos/Piebald-AI__claude-code-system-prompts.md: asks before hard-to-reverse actions unless instructions pre-authorize them; a high-initiative setting counts landing an approved PR as revertible (unmeasured)
- sources/repos/openai__codex.md: a reviewer model's named risk level sets the outcome: low and medium allow, high needs authorization, critical always denies (unmeasured)

## Notes
- Owner notes, kept verbatim: sources/owner/2026-11-25-controls-follow-cost-level-notes.md

## History
- 2026-11-19 b173: created from the owner's cost-of-error decision record
- 2026-11-19 f-b173: name and statement reworded so the outside rule sets level A only, as decided; 'hold the rest in a fixed boundary' dropped from Notes, not decided (verifier b173, log 22999)
- 2026-11-19 f-b173: spec-harness Implementations line removed: the rule is already stored as technique gate-admission-four-questions, not attached here since its real-failure condition gates guards on past incidents, not cost level (verifier b173, log 23001)
- 2026-11-19 f-b173: trial priority stays a Note here, not its own idea (owner ruling 2026-11-19; verifier b173, missed item)
- 2026-11-19 f-b173: fixed-boundary relation reason no longer claims most actions run inside a fixed boundary (not decided by the owner)
- 2026-11-23 b181: models-misjudged-own-command-risk attached as evidence+ from the ClayBuddy repo study; statement unchanged
- 2026-11-24 b182: refined with the Claude Code system-prompts archive (reversibility and blast radius decide confirmation; a user setting moves merge below the ask line); statement unchanged
- 2026-11-24 b182: refined with the OpenAI Codex repo study; statement unchanged
- 2026-11-25 b191: Notes moved verbatim to sources/owner/2026-11-25-controls-follow-cost-level-notes.md and linked, per owner answer notes-and-word-cap (b), to free room under the word cap; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/1 (review/verification-1-metadata-2026-11-26.json): relation why (to review-checks-correctness-not-need)
- 2026-11-26 verification closeout: metadata aligned with the approved verification/8 (review/verification-8-metadata-2026-11-26.json): relation why (to budget-risk-factors-per-task); relation why (to review-only-the-anomalies)
- 2026-11-26 verification closeout: metadata aligned with the approved verification/9 (review/verification-9-metadata-2026-11-26.json): relation why (to remeasure-checker-on-change)
