---
type: owner
date: 2026-11-26
decision: harness-engineering/5
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-harness5-pending-question.md, as displayed)
atlas_event: none (to be recorded with the other Harness engineering decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, harness-engineering/5: which tools an agent has, and how it uses them

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Harness engineering — decision 5 of 11: which tools should an agent have, and how should it use them?**

I recommend choosing tools around the task and the agent’s role, making useful actions easy while keeping the agreed boundaries enforced.

In practice:

- Give the agent the capabilities its current work needs, using the least powerful suitable tools. Prefer clear, task-shaped tools and remove confusing duplication where that helps. Keep alternatives that serve different needs; neither a fixed small tool count nor one tool per action is the goal. A planning or review role may need a different set from an implementation role.
- Use structured tools when their explicit arguments and results help the system validate, authorize, display or review an action. The requirement is that consequential actions and their actual targets are checked and controlled through every available route, with permission enforced outside the model where the action happens. A dedicated tool is one way to achieve this; a properly controlled command-line route can also work. A tool’s name, a well-formed request or matching shell-command text alone does not establish permission. A general shell remains available when the task needs it within the boundaries already agreed.
- Let the agent combine tool calls in a script or batch when it improves the work. Run independent actions together where appropriate, while respecting dependencies and required inspection or authorization points. A batch must not act on targets before the agent has inspected them when that inspection is required. Keep permissions, data-flow restrictions, shared limits and stop controls effective inside scripts and workers; preserve individual failures and uncertain outcomes rather than reporting the whole batch as successful.
- Allow ordinary task-specific helper scripts and tests inside the approved workspace when useful. Check that they do the intended job, and compare their benefit proportionately with existing tools, including the cost of building and fixing them. No mandatory tool-writing prompt, per-step reminder or experiment before every small helper is needed. Installing or activating reusable agent tooling follows the admission rules already agreed; a helper cannot rewrite live controls or expand its own authority.
- Choose when to show or discover tools by what the work needs. A large catalog can be usable when tools are discoverable without loading every definition at once. Keep needed tools findable, make unavailable capabilities clear, and check that filtering does not silently remove a valid way to finish. Delayed exposure may help in some tasks; an arbitrary number of failures is not a universal trigger. Hiding a tool from the model does not revoke access through other routes.
- Make processes accessible and understandable through a suitable interface. Files and code are often useful, but a process in a supported application or wiki is not automatically unusable. Being able to read a process does not grant permission to change it. Extensions that alter tools, context or results need the same admission and authority checks, and must preserve relevant source, status and failure information.

I would replace the draft’s blanket requirements for separate structured tools, no overlapping tools, measured benefit before any scripting, and processes stored only as editable files with these requirements. The check should cover useful task completion as well as bypasses through alternate routes, scripts and batches, using the actual model and workflow where behavior matters. No particular tool framework, proxy or extra service is required.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of this decision only; the later Harness engineering decisions remain pending. A tool's name or a well-formed request grants no permission. Not yet recorded in the Atlas (theme closeout).
