---
repo: deep-spin__SEQUOR
url: https://github.com/deep-spin/SEQUOR
commit: 6574f28abcc128f2a497ef8a7bf5b628aa432903
studied: 2026-11-16
files_read: [README.md, pipeline/README.md, multi_if/README.md, docs/index.html, multi_if/evaluation.py, multi_if/conversation.py, pipeline/combine_phases/intersect_constraints.py, pipeline/best_judge/evaluate_judges.py, pipeline/best_judge/data.py, pipeline/triviality/llm_judge.py, pipeline/subjectivity/plot_judge_agreement.py]
---
SEQUOR is a benchmark (COLM 2026) for multi-turn constraint following: real constraints mined from conversations are filtered by LLM judges, then given, replaced or accumulated across up to 50 user turns, and an LLM judge scores each turn. The repo reports no result numbers; they are in the paper.

## Items

### 1. technique: Benchmark constraints are kept only if LLM judges rate them satisfiable across tasks, non-trivial (not already met by responses produced without the constraint) and objective (high agreement among several judges), each at >= 70%.
file: `pipeline/README.md`
> This phase evaluates if the constraints are trivially followed without active effort. We pair constraints with tasks, collect model responses to the tasks without specifying any constraint, and use LLM judges to determine whether the constraint is nevertheless satisfied. Afterwards, we plot their agreement.
file: `pipeline/README.md`
> This phase verifies the objectivity of constraints. It employs multiple LLM judges to review model responses and calculates their level of agreement on whether constraints are followed or not. High agreement implies the constraint is objective and unambiguously verifiable, whereas low agreement implies a subjective constraint.
file: `pipeline/README.md`
>     --satisfiability-threshold 70.0 \
>     --subjectivity-threshold 70.0 \
>     --triviality-threshold 70.0 \
file: `pipeline/combine_phases/intersect_constraints.py`
>     return {c: p for c, p in constraints.items() if p >= threshold}

### 2. technique: Validate an LLM judge with labels made by construction: strong models answer each of 500 task-constraint prompts once told to follow the constraint and once told NOT to, giving gold Yes/No responses the candidate judges are scored against.
file: `pipeline/best_judge/data.py`
>     positive_template = "Address the following task while adhering to the given constraint.\n\nConstraint:\n{constraint}\n\nTask:\n{task}"
file: `pipeline/best_judge/data.py`
>     negative_template = "Address the following task WITHOUT adhering to the given constraint. I repeat: your answer must NOT follow the constraint.\n\nConstraint:\n{constraint}\n\nTask:\n{task}"
file: `pipeline/README.md`
>     --num-prompts 500 \
file: `pipeline/best_judge/evaluate_judges.py`
> 2. Evaluates judgments on positive.jsonl (gold: Yes) and negative.jsonl (gold: No)

### 3. technique: Multi-turn adherence is judged turn by turn and one constraint at a time, at temperature 0, with the prompt sent as a user message; the verdict is the last "Final Verdict: [[Yes/No]]" match, with a looser fallback regex.
file: `multi_if/README.md`
> For each run, submit an evaluation job with `submit_generate_evals.py`. The judge model (e.g., `openai__gpt-oss-120b`) evaluates constraint adherence turn by turn, considering one constraint at a time.
file: `multi_if/evaluation.py`
>     # Use user role instead of system role - many models only respond to user messages
>     messages = [{"role": "user", "content": system_content}]
file: `pipeline/best_judge/evaluate_judges.py`
>     Looks for the last occurrence of "Final Verdict: [[Yes/No]]".
>     If not found, allows for missing brackets and colon.

### 4. technique: Task completion is judged separately from constraint adherence, by a judge that does not see the constraints, so a response cannot score by obeying constraints while ignoring the task.
file: `multi_if/README.md`
> For each run, submit a task evaluation job with `submit_generate_task_evals.py`. The judge model evaluates, turn by turn, whether each model response meaningfully addresses the given task without seeing the associated constraints.

### 5. technique: Five instruction-drift regimes over 50-turn conversations: one constraint held throughout, a tuple of three held, a constraint replaced every 5 or 10 turns, constraints added every 5 or 10 turns up to three, and a random mix.
file: `multi_if/README.md`
> A constraint is given in the first turn and replaced every `step_size` turns. Each constraint must be followed until it is replaced. We consider two `step_size` values: 5 and 10.
file: `multi_if/README.md`
> A constraint is given in the first turn, and additional ones are added every `step_size` turns, up to a maximum of three. Constraints accumulate; once introduced, they must be followed thereafter. We consider two `step_size` values: 5 and 10.
file: `multi_if/README.md`
>     --job.max_turns 50 \

### 6. technique: Multi-constraint tuples are screened for contradictions by judge agreement, and a tuple-task pair is kept only when all three judges agree a sampled response satisfies every constraint, then a 70% threshold filter is applied.
file: `pipeline/README.md`
> This phase groups individual constraints into $N$-tuples; in our work, we consider only tuples of 3 constraints. It first samples tasks and maps them to combinations of constraints, and checks judge agreement to filter out tuples with contradictory constraints.
file: `pipeline/README.md`
> # For each model used to collect responses, retain all tuple-task pairs for which all judges agree the answer satisfies all associated constraints
file: `pipeline/README.md`
>     --threshold 70
