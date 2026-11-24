---
id: harness-engineering/1
theme: harness-engineering
question: Which steps run as code rather than model calls?
principle: Run each step as code unless a model call measurably beats the code version on your tasks, and gate any paid model step behind cheap code checks.
check: 'List every model call in the pipeline and every write that must persist. PASS: each model call has a recorded comparison against a rule or code baseline on your own tasks, or a written note that its input has no fixed form; any cheap code check able to reject the input runs before it; every must-persist write is executed by harness code. PARTIAL: some model calls lack that record, or a cheap check runs after the paid call. GAP: no model call has a baseline record, or a must-persist write depends on the model choosing to call a tool.'
status: proposed
ideas:
- deterministic-baseline-first
- durable-writes-run-by-the-harness
loose: []
from:
- harness-engineering/1
audit: passes
---
**Default:** Run each step as code unless a model call measurably beats the code version on your tasks, and gate any paid model step behind cheap code checks. Build the rule-based version first as the baseline the model call must beat. A write that must persist, such as saving memory, is a step code can do: the harness runs it as a command, never as a tool call the model may skip. This governs single steps with a fixed-form input; how far to script a capable agent's overall investigation is [decision: "How much of a capable agent's procedure does the harness script?"].
**Why:** Code is repeatable and free per call, and in several studies a plain rule or retrieval step nearly tied or beat the added model step (rule-based workflow induction, embedding retrieval over LLM reranking). Model tool calls for must-persist writes went missing silently by mode or model.
**Changes when:** The input has no fixed form: rules phrased as facts escaped regex classifiers while model calls caught most, so there is no rule baseline and the model step stands on its own eval. The model step does what rules cannot: model-written mutants reproduced real bugs that rule operators did not.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
