---
id: harness-engineering/3
theme: harness-engineering
question: How much of a capable agent's procedure does the harness script?
principle: For a capable model on investigative work, constrain what it may touch and check what it returns rather than scripting its steps, stages or role pipeline.
check: 'Read the agent''s system prompt and control code for one investigative task type. PASS: they fix tool and permission scope and an output check, and give the question without a mandated step order within a unit of work (an outside unit list for work longer than one context window does not count as a step order), or any mandated order cites a measured comparison against the free agent on your tasks. PARTIAL: steps are scripted with no recorded comparison, but outputs are checked. GAP: steps are scripted and nothing checks the output.'
status: proposed
ideas:
- dont-prescribe-the-investigation
loose:
- generation-unit-size-matters
- seed-the-loop-with-a-draft
from:
- harness-engineering/3
audit: passes
---
**Default:** For a capable model on investigative work, constrain what it may touch and check what it returns rather than scripting its steps, stages or role pipeline. The supporting test was read-only diagnosis with a single answer; work whose output needs independent acceptance was not tested. Single fixed-form steps inside the work still follow [decision: "Which steps run as code rather than model calls?"]. When the work exceeds one context window, [decision: "How does long or failed work keep its progress?"] takes precedence on splitting it into listed units with checked acceptance; that list fixes what is accepted and when, not how a unit is worked, which stays unscripted under this decision.
**Why:** A fixed verification harness found fewer planted defects than an agent driving the tools, and a one-session harness with three small runtime tools was reported to match elaborate scaffolds on ML engineering. Prescribed steps become dead weight when their premise is wrong.
**Changes when:** A fixed pipeline measurably matches the free agent on your tasks (a fixed localize, repair, validate pipeline was reported to match agents on issue resolution): keep the cheaper pipeline. The model is weak (minimal agents trailed a heavier scaffold on one benchmark and failed at the first step where workflows succeeded; a free GPT-3.5 agent got lost without phase tool lists) or several agents must coordinate (a numbered coordination workflow beat a situational-awareness prompt): script the procedure and measure it.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
