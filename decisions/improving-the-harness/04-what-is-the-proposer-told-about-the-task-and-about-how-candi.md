---
id: improving-the-harness/4
theme: improving-the-harness
question: What is the proposer told about the task and about how candidates are scored?
principle: 'Write known task rules into the seed and state the real objective and quality criteria in the proposer''s prompts, but keep held-out cases, their answers and exploitable grader details from the proposer.'
check: 'Read the seed and every proposer or editor prompt template. PASS: the seed states the task''s known rules and the templates state the objective and quality criteria, and no held-out case, its answer, scoring code, the evaluator''s term weights or benchmark identity reaches the proposer (exception: the evaluator weights a term the task statement does not name and a held-out comparison run for this evaluator, with and without the weights, is on record; then the weights may be given) (per-variant outcome records supplied to the proposer do not count against this). PARTIAL: only one of the two holds. GAP: neither holds.'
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
**Default:** Write known task rules into the seed and state the real objective and quality criteria in the proposer's prompts, but keep held-out cases, their answers and exploitable grader details from the proposer. Exploitable details are those a candidate could fit instead of doing the work: the benchmark's identity, scoring code and its term weights, test cases and their answers. Do not rely on search to discover a task rule the seed omits. Outcomes of evaluated variants still reach the proposer as set by [decision: "When searching for a better prompt or harness, how should we generate candidates and learn from earlier attempts?"]; what is withheld is held-out material and exploitable grader detail, not the objective, the quality criteria or the results.
**Why:** All of this rests on implementations without measurement; no source compared proposer prompts with and without measurement detail. MIPRO's authors state that optimizers cannot infer rules absent from the seed; Harness² fills its editor prompts with levers, yardstick, domain guidance and selection checks that describe the work, and refuses the words benchmark, evaluation, grader, rubric and score there. One search does the opposite and tells its strategist the evaluator's weights; it is the exception under Changes when, not support for the Default.
**Changes when:** The evaluator weights a term the task statement does not name, so work aimed at the nominal task stalls: FrugalEvo has a model read the evaluator before search and tell the strategist what it actually rewards, weights included (unmeasured). There the weights are told to the proposer rather than withheld; compare both arms on held-out tasks before adopting either.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: proposer now gets the real objective and quality criteria; only held-out cases, answers and exploitable grader details are withheld; Why states the support is unmeasured implementations
- 2026-11-24: second correction after review check: Harness² quoted as its idea line states it; FrugalEvo, which tells the strategist the evaluator's weights, moved from Why to Changes when as the exception, and term weights named as withheld grader detail in Default and check
- 2026-11-24: check closed per review checker: exemption tied to a recorded held-out comparison
- 2026-11-27: citation text of improving-the-harness/3 updated to its renamed question ("When searching for a better prompt or harness, how should we generate candidates and learn from earlier attempts?"); policy, check, frontmatter and audit unchanged; improving-the-harness/4 stays pending.
