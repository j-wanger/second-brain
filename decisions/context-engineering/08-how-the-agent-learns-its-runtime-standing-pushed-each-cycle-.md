---
id: context-engineering/8
theme: context-engineering
question: 'How the agent learns its runtime standing: pushed each cycle or pulled on request'
status: proposed
ideas:
- pull-status-not-pushed-nudges
- state-budget-standing-each-cycle
---
**Default:** For runtime status such as time left and hardware use, give the agent a tool it calls when it wants it, not reminders pushed at fixed intervals [[pull-status-not-pushed-nudges]]. An agent working under a fixed budget is told in each cycle's prompt where it stands against that budget, such as commands run, fixes suggested and fixes needed [[state-budget-standing-each-cycle]].
**Why:** In one study the pulled tool helped and fixed pushes hurt [[pull-status-not-pushed-nudges]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
