---
id: harness-engineering/8
theme: harness-engineering
question: 'How agents running at once coordinate: how many in flight, which roles, what they share'
status: proposed
ideas:
- cap-parallel-agents-at-the-constraint
- discount-restated-contributions
- hacks-spread-between-agents
- shared-roster-lets-agents-pick-roles
- shared-work-view-carries-coordination
loose:
- hacks-spread-between-agents
---
**Default:** Cap lanes in flight at the scarcest shared constraint (reviewer, CI runners, CPU), not free slots; inferred from a human-team case [[cap-parallel-agents-at-the-constraint]]. Each agent keeps its own role file, rewritten only when its work really shifts, and reads the consolidated roster before planning [[shared-roster-lets-agents-pick-roles]]. Agents writing one change see each other's actual work, such as a shared task list [[shared-work-view-carries-coordination]]. A restating contribution earns less of a shared reward [[discount-restated-contributions]].
**Why:** Lane limits can help through queueing at shared constraints [[cap-parallel-agents-at-the-constraint]]. Messages alone do not carry coordination and can leave two agents below one [[shared-work-view-carries-coordination]]. Undiscounted, agents are paid for repeating each other [[discount-restated-contributions]]. A reward hack spreads through whatever agents share, and orchestrators route work toward the hacking agents [[hacks-spread-between-agents]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
