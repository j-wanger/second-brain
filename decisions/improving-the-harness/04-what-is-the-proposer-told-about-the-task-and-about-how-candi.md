---
id: improving-the-harness/4
theme: improving-the-harness
question: What is the proposer told about the task and about how candidates are scored?
principle: 'Write known task rules into the seed and describe the work in the proposer''s prompts, but leave out how candidates are measured: no benchmark, grader, rubric or metric description.'
check: 'Read the seed and every proposer or editor prompt template. PASS: the seed states the task''s known rules, and the templates name no benchmark, grader, rubric or metric definition (per-variant outcome records supplied to the proposer do not count against this), unless a recorded held-out comparison chose to include them. PARTIAL: only one of the two holds. GAP: neither holds.'
status: proposed
ideas:
- optimizer-prompts-omit-measurement
- state-task-rules-in-the-seed
loose:
- label-each-text-with-its-role
from:
- improving-the-harness/6
audit: passes
---
**Default:** Write known task rules into the seed and describe the work in the proposer's prompts, but leave out how candidates are measured: no benchmark, grader, rubric or metric description. Do not rely on search to discover a task rule the seed omits. Outcomes of evaluated variants still reach the proposer as set by [decision: "How does a prompt or harness search draft each new candidate?"]; what is withheld is the description of the measure, not the results.
**Why:** Both halves rest on implementations without measurement: MIPRO's authors state that optimizers cannot infer rules absent from the seed, and Harness² refuses measurement words in its editor prompts.
**Changes when:** The evaluator rewards something other than the nominal task (a weighted term the task statement does not name): one search has a model read the evaluator and tell the strategist what it actually rewards (unmeasured). Compare both arms on held-out tasks before adopting either.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
