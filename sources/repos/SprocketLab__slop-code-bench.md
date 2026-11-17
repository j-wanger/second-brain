---
repo: SprocketLab__slop-code-bench
url: https://github.com/SprocketLab/slop-code-bench
commit: af5a9cbc311605b5cceb80200ca9832bdff2d7b1
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/FAQ.md, docs/KNOWN_ISSUES.md, docs/metrics/interpreting-results.md, docs/metrics-reference.md, docs/contributing-problems/README.md, configs/prompts/anti_slop.jinja, configs/prompts/just-solve.jinja, configs/prompts/plan_first.jinja, configs/prompts/plan-and-test.jinja, configs/rubrics/llm_judge.jsonl, configs/rubrics/templates/criteria_with_pn.j2, configs/rubrics/templates/no_expl.j2, src/slop_code/agent_runner/runner.py, src/slop_code/agent_runner/agent.py, src/slop_code/metrics/rubric/carry_forward.py, src/slop_code/metrics/checkpoint/extractors.py, src/slop_code/metrics/checkpoint/mass.py, src/slop_code/metrics/checkpoint/delta.py, .claude/agents/spec-compliance-judge.md]
---
SlopCodeBench is a benchmark harness that runs coding agents through multi-checkpoint problems where each checkpoint extends the spec and the agent must extend its own earlier code, then scores both test correctness and code-quality degradation (verbosity, erosion) across checkpoints. The paper's numbers are not in the repo.

## Items

### 1. technique: Long-horizon coding eval keeps the agent's workspace across spec checkpoints but resets its context each checkpoint, swaps in a continuation prompt, and stops the run once a checkpoint fails its pass policy.
file: `src/slop_code/agent_runner/runner.py`
> logger.info(
>             "Resetting agent context for the checkpoint",
>             checkpoint=checkpoint.name,
>         )
>         self.agent.finish_checkpoint(reset_context=True)
file: `src/slop_code/agent_runner/runner.py`
> if did_fail_tests and self.run_spec.pass_policy != PassPolicy.ANY_CASE:
>             logger.info(
>                 "Checkpoint failed due to solution failing tests and thus not passing pass policy"
>             )
file: `configs/prompts/just-solve.jinja`
> {% else -%}
> Keep using the same virtual environment you started with, update `requirements.txt` with any new dependencies you need.

### 2. technique: Code-quality LLM judge uses a JSONL rubric where each criterion is typed (verbosity vs erosion) and carries positive and negative indicator examples rendered into the judge prompt.
file: `configs/rubrics/llm_judge.jsonl`
> {"name": "narration_comments", "category": "documentation_noise", "type": "verbosity", "description": "Comments that narrate code flow with phrases like 'Step 1:', 'First,', 'Now we', 'Next,' immediately before code that does exactly what the comment says."
file: `configs/rubrics/templates/criteria_with_pn.j2`
> Positive Indicators:
> {% for indicator in item.positive_indicators -%}
> - {{ indicator }}
> {% endfor -%}

### 3. technique: Judge prompt is tuned for recall over precision: it demands every occurrence, tells the judge to flag doubtful spans at lowest confidence, and records a 1-5 confidence per flagged line span.
file: `configs/rubrics/templates/no_expl.j2`
> - The "confidence" field is a number between 1 and 5, 1 being the lowest and 5 being the highest, indicating how certain you are about the flagged span fully satisfying the criteria.
file: `configs/rubrics/templates/no_expl.j2`
> 1. **Exhaustive Coverage**: Find EVERY occurrence, not just the first or most obvious
> 2. **No False Negatives**: When in doubt, flag the span with the lowest confidence level. We WILL NOT accept any missed flags.

### 4. technique: Judge flags from the previous checkpoint are carried forward with shifted line numbers when the unified diff shows their span unchanged and the judge did not re-flag it, so judge noise does not erase persistent issues.
file: `src/slop_code/metrics/rubric/carry_forward.py`
> For each grade from the previous checkpoint:
>     1. Check if the grade's span is in an unchanged region (based on diff)
>     2. Calculate new line numbers with offset adjustments
>     3. Check if the grade was already re-flagged in the new checkpoint
>     4. If unchanged and not re-flagged, carry it forward

### 5. technique: Structural degradation of agent code is tracked as complexity mass (cyclomatic complexity times sqrt of SLOC per function), the share of mass in functions with CC over 10, and per-checkpoint churn ratio.
file: `src/slop_code/metrics/checkpoint/mass.py`
> mass = symbol.get("complexity", 0) * math.sqrt(sloc)
>         total_mass += mass
>         if symbol.get("complexity", 0) > 10:
>             high_cc_mass += mass
file: `src/slop_code/metrics/checkpoint/delta.py`
> # Compute churn ratio: (lines_added + lines_removed) / prev_total_lines

### 6. instance: Prompting against known agent-code smells is treated as an experimental axis: an anti_slop prompt variant lists gotchas (defensive try/catch, casts, trivial wrappers, narration comments) beside just-solve and plan-first variants. (unmeasured)
file: `configs/prompts/anti_slop.jinja`
> - Minimize the following gotchas:
>   - Extra defensive checks or try/catch blocks that are abnormal.
>   - Casts to get around type checking
>   - Variables that are only used a single time after declaration.
>   - Extra comments that a human wouldn't add.
>   - Trivial wrappers
