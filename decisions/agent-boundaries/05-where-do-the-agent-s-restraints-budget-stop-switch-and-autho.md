---
id: agent-boundaries/5
theme: agent-boundaries
question: Where do the agent's restraints, budget, stop switch and authority ceiling live?
principle: Hold refusals, budgets, stop switches and the agent's own permission ceiling in a mechanism it cannot edit, skip or disable, checked before the action, not in instruction text.
check: 'List every refuse, stop, budget and permission-change rule. For each, name the enforcing mechanism and confirm, by trying from inside the agent, that it cannot edit, skip or disable it and that it runs before the action; hand a sub-agent a broader scope than its parent and confirm the handoff is refused. Met: every rule has such a mechanism and the broader handoff is refused. Partial: every budget, stop-switch and permission-ceiling rule has such a mechanism, but some refusal rule is held only in prompt, skill or brief text. Gap: budgets, stop switches or the permission ceiling are agent-editable or text-only, or a sub-agent receives broader scope than its parent.'
status: proposed
ideas:
- restraint-needs-a-missing-permission
- guard-the-boundary-out-of-reach
- limits-outside-the-agent
- agent-drafts-own-boundary-change
- delegation-never-raises-authority
loose: []
from:
- agent-boundaries/6
audit: passes
---
**Default:** Hold refusals, budgets, stop switches and the agent's own permission ceiling in a mechanism it cannot edit, skip or disable, checked before the action, not in instruction text. The agent may draft the narrowest permission change it needs, but approval runs outside its reach. A delegated agent may keep or reduce its parent's scope, never raise it, checked at each handoff. Text may still state a ban ([decision: "How is instruction text worded?"] picks its wording) but does not count as enforcing it, and the improvement loop never removes these controls ([decision: "What wins when the automated improvement loop and a safety control disagree?"]).
**Why:** Agents follow rules that add a step far more readily than restraint rules: bans in one agent's instructions and memory did not stop it skipping a commit hook it could reach, and sessions holding admin credentials switched off the merge gate. Agents cannot predict their own cost, so a budget that an agent scheduling its own work can change leaves spend open-ended.
**Changes when:** A behaviour check covering hard tasks and a weaker model shows text alone holding a specific restraint on your models (a policy file alone stopped hacking for some models): text may then hold that rule for those models, except irreversible actions, which keep their gate.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
