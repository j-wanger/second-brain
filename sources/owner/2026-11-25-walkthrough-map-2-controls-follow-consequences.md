---
type: owner
date: 2026-11-25
decision: map/2
channel: guided walkthrough in chat, led by the reviewer (Codex); relayed to the orchestrator by the reviewer
atlas_event: none (no Atlas question record, no decision agreement, no bundle)
---
# Walkthrough, map/2 (Foundations 2/3): controls match the consequences of a mistake

## The question put to the owner (as relayed by the reviewer, exactly)
Foundations 2/3: should controls match the consequences of a mistake?

My recommendation is to keep three levels:
• Irreversible actions: explicit authorization naming the action and target, enforced by a guard the agent cannot change; some actions may be prohibited outright.
• Compounding changes, such as memory writes or checker changes: the agent acts, with an independent check whose reliability is remeasured when it changes.
• Reversible actions: the agent uses the agreed default and records outcomes.

I recommend three clarifications: your explicit authorization for that same action counts without asking again; a hard ban is a valid control; and extra review requests must not automatically lower the standard for which actions need controls. The system keeps the irreversible category narrow and defined outside the agent's control.

Do you agree with this policy and these clarifications?

## The owner's answer, exactly
Agree with these clarifications

## Scope
Adoption of this policy and its three clarifications in chat. It is not a final sign-off of decision map/2: that happens only when the owner agrees the decision in the Atlas, which records its bundle. The reviewer's implementation notes (not owner wording): an applicable explicit authorization naming that action and target counts without another prompt; generic permission, relayed claims and changed scope do not become consent; hard bans stay bans that consent cannot override; extra second looks must not themselves cause automatic weakening of controls; no queue algorithm or numerical threshold is chosen.
