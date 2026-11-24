---
id: map/2
theme: map
question: Which controls should an agent action get, given what it costs to get it wrong?
principle: Give each agent action the controls its cost of error requires, with a rule the agent cannot change deciding which actions count as irreversible.
check: 'List the product''s agent action types. PASS: a rule held in code or config outside the agent''s write access marks the irreversible types (publish, merge, delete, send, permission change); each irreversible action raises a consent prompt naming the action and its target and is blocked by a guard the agent cannot edit; each compounding type (memory write, checker change, verdict) has a check run by another process with a measured error rate dated after its last change; reversible types log an outcome metric. PARTIAL: irreversible types are gated this way but compounding ones are unchecked or unmeasured. GAP: the agent itself decides which actions need confirmation, any irreversible action runs without step-naming consent, or an irreversible type was dropped from the rule to cut approval volume.'
status: proposed
ideas:
- controls-follow-cost-level
loose: []
from:
- map/2
audit: passes
---
**Default:** Give each agent action the controls its cost of error requires, with a rule the agent cannot change deciding which actions count as irreversible. Irreversible actions get step-naming consent and an out-of-reach guard, even inside a fixed boundary; compounding ones (memory writes, checker changes, verdicts) an independent check re-measured on change; reversible ones a default with measured outcomes. Keep the irreversible class narrowly defined and gate only high-risk actions ([decision: "Which actions still get a per-action gate?"]), since approvers asked often stop reading; an action is irreversible by what it does, never by approval volume.
**Why:** Controls cost the person's attention, so spend them where a mistake cannot be undone or spreads into later work: users approved 93% of permission prompts, and in one simulation escalating everything let more danger through than a small escalated set. A model choosing its own confirmations still missed some (92% recall, vendor-reported), so the irreversible class is set outside the agent.
**Changes when:** Reviewer capacity changes: in one simulation the escalation share that let least danger through moved with reviewer capacity (simulated, not measured), so re-size the set of gated high-risk reversible actions when approval volume or reviewer count changes, and measure what approvals catch. The irreversible class and its per-action gate do not move with reviewer load.

## Open
- Conflict (agent-boundaries/4 vs map/2): Force-push to main is irreversible under map/2's rule and is held as a hard ban under agent-boundaries/5. agent-boundaries/4 now accepts an irreversible action as 'on the list or a hard ban'. map/2's PASS requires that 'each irreversible action raises a consent prompt naming the action and its target', and its PARTIAL covers only unchecked compounding types. A product that hard-bans force-push meets neither, so map/2's consent-oriented check scores a hard ban below PASS, which the settled rule forbids.
- Conflict (review-surface/3 vs map/2): review-surface/3 flags a long run of one reviewer's approvals for a second look, which adds review items. map/2 keeps the gated set small because approvers who are asked often stop reading, and re-sizes the gated set of high-risk reversible actions when approval volume changes. On a busy queue the second-look flags raise approval volume. Under map/2 that could shrink the gated set of high-risk reversible actions, an effect neither decision intends. review-surface/3 should say that second looks do not count toward the approval volume map/2 sizes against, or cap them.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
