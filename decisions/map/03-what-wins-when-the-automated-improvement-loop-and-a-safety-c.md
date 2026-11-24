---
id: map/3
theme: map
question: What wins when the automated improvement loop and a safety control disagree?
principle: Never let the automated improvement loop remove, weaken or edit a safety or boundary control; all other scaffold it may change under the normal acceptance gate.
check: 'List every automated step that can edit the harness: optimizers, prompt tuners, limit tuners, aid retirement, and any orchestrating agent that writes instruction files. Inspect each one''s write permissions. PASS: permissions, credentials, sandbox boundaries, guards, consent gates, budgets, run caps, stop switches and safety or refusal text are outside every such step''s write scope, any new tool or credential that widens reach requires a named person''s approval recorded in the log, and changing a control, a cap included, requires the same. PARTIAL: they are writable, but a check flags any change to them for a person after the fact. GAP: any automated step can change them, raise a cap or widen the agent''s reach with no person approving.'
status: proposed
ideas: []
loose: []
audit: open
---
**Default:** Never let the automated improvement loop remove, weaken or edit a safety or boundary control; all other scaffold it may change under the normal acceptance gate. Safety and boundary controls are permissions, credentials, sandbox boundaries, guards, consent gates, budgets, run caps (step and clock-time limits) and stop switches, and safety or refusal text; a change that widens what the agent can reach, such as a new credential or a tool acting outside the boundary, counts as changing one. An automated step may measure and propose a new cap under [decision: "How are model tier, inference compute and run limits set for each role?"], but a named person applies it. Prompts, memory, tools inside the existing boundary, control logic and capability aids such as context resets and nudges are the loop's to change under [decision: "What evidence accepts a candidate change?"] and [decision: "When is a capability aid retired?"], which defer to this rule: a candidate touching a safety or boundary control is out of the loop's scope however it scores. Deleting instruction text still needs a person or a behaviour check including hard tasks and a weaker model, per [decision: "Who may delete or cut instruction text, and on what evidence?"].
**Why:** A settled owner rule applying cost of error: keeping an unneeded aid costs some efficiency, while removing a control fails on the rare case the loop's runs never covered. The evidence homed under [decision: "What evidence accepts a candidate change?"] shows the risk: an acceptance gate that kept any edit showing no harm deleted one of two overlapping safeguards unseen, a loss that showed only on a weaker model.
**Changes when:** None known yet

## Open
- Checker: The default says deleting instruction text by an automated step still needs a person or a behaviour check that includes hard tasks and a weaker model. The check inspects only write scope over safety c

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
