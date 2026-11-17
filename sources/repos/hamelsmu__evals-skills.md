---
repo: hamelsmu__evals-skills
url: https://github.com/hamelsmu/evals-skills
commit: 22418da2bfb159f28a1b0dcf64e969e14ae56c99
studied: 2026-11-16
files_read: [README.md, meta-skill.md, questions.md, skills/eval-audit/SKILL.md, skills/error-analysis/SKILL.md, skills/write-judge-prompt/SKILL.md, skills/validate-evaluator/SKILL.md, skills/evaluate-rag/SKILL.md, skills/generate-synthetic-data/SKILL.md, skills/build-review-interface/SKILL.md]
---
A deprecated set of agent skills (Markdown SKILL.md files, no code) that guide a coding agent through building LLM evaluations: error analysis, judge prompts, judge validation, RAG evals, synthetic data and review UIs, plus a meta-skill on how to write skills.

## Items

### 1. idea: Build evaluators only after error analysis on about 100 traces; let failure categories emerge from reading traces and stop when the last 20 reveal no new failure types.
file: `skills/error-analysis/SKILL.md`
> **Target: ~100 traces.** This is roughly where new traces stop revealing new kinds of failures. The number depends on system complexity.
file: `skills/error-analysis/SKILL.md`
> Stop reviewing when new traces aren't revealing new kinds of failures. Roughly: ~100 traces reviewed with no new failure types appearing in the last 20. The exact number depends on system complexity.
file: `skills/error-analysis/SKILL.md`
> - **Brainstorming failure categories before reading traces.** Read first, categorize what you find.
> - **Starting with pre-defined categories.** A fixed list causes confirmation bias. Let categories emerge.

### 2. idea: When annotating a failing trace, record only the first thing that went wrong, because downstream errors cascade from it.
file: `skills/error-analysis/SKILL.md`
> For failures, note what went wrong. Focus on the **first thing that went wrong** in the trace — errors cascade, so downstream symptoms disappear when the root cause is fixed. Don't chase every issue in a single trace.

### 3. idea: Fix prompt gaps, missing tools and engineering bugs before building any evaluator; reserve evaluators for failures that persist and that you will iterate on, and prefer code checks to LLM judges.
file: `skills/error-analysis/SKILL.md`
> If a clear fix resolves the failure, do that first. Only consider an evaluator for failures that persist after fixing.
file: `skills/error-analysis/SKILL.md`
> **For failures that warrant an evaluator:** prefer code-based checks (regex, parsing, schema validation) for anything objective. Use write-judge-prompt only for failures that require judgment. Critical requirements (safety, compliance) may warrant an evaluator even after fixing the prompt, as a guardrail.

### 4. idea: An LLM judge should check exactly one failure mode with binary Pass/Fail, few-shot examples (including borderline ones) from a training split only, and a critique emitted before the verdict.
file: `skills/write-judge-prompt/SKILL.md`
> Design a binary Pass/Fail LLM-as-Judge evaluator for one specific failure mode. Each judge checks exactly one thing.
file: `skills/write-judge-prompt/SKILL.md`
> - Include at least one clear Pass, one clear Fail, and one borderline case. Borderline examples are the most valuable — they teach nuance.
file: `skills/write-judge-prompt/SKILL.md`
> The output must include a critique before the verdict. Placing the critique first forces the judge to articulate its assessment before committing to a decision.
file: `skills/write-judge-prompt/SKILL.md`
> If you need to capture severity, use multiple binary judges (e.g., "factually wrong" and "dangerously wrong") rather than one ordinal scale.

### 5. idea: Give a judge only the context its decision needs (e.g. retrieved context plus answer for faithfulness), and only the relevant snippet of long documents.
file: `skills/write-judge-prompt/SKILL.md`
> Feed only what the judge needs for an accurate decision:
file: `skills/write-judge-prompt/SKILL.md`
> For long documents, feed only the relevant snippet, not the entire document.

### 6. idea: Validate judges against expert human labels split train 10-20% / dev 40-45% / test 40-45%, measured by TPR and TNR (target above 90%), not raw accuracy; run the test set once.
file: `skills/validate-evaluator/SKILL.md`
> 1. Split human-labeled data into train (10-20%), dev (40-45%), test (40-45%)
> 2. Run judge on dev set and measure TPR/TNR
> 3. Iterate on the judge until TPR and TNR > 90% on dev set
> 4. Run once on held-out test set for final TPR/TNR
file: `skills/eval-audit/SKILL.md`
> **Finding if using accuracy:** With class imbalance, raw accuracy is misleading: a judge that always says "Pass" gets 90% accuracy when 90% of traces pass but catches zero failures. Use TPR and TNR, which map directly to bias correction. Use `validate-evaluator`.

### 7. idea: Correct an LLM judge's raw production pass rate for its known errors with the Rogan-Gladen formula and report a bootstrap confidence interval, not a point estimate.
file: `skills/validate-evaluator/SKILL.md`
> theta_hat = (p_obs + TNR - 1) / (TPR + TNR - 1)
file: `skills/validate-evaluator/SKILL.md`
> Clip to [0, 1]. Invalid when TPR + TNR - 1 is near 0 (judge is no better than random).
file: `skills/validate-evaluator/SKILL.md`
> - **Improving TPR narrows the confidence interval more than improving TNR.** The correction divides by `(TPR + TNR - 1)`, so a low TPR shrinks the denominator and amplifies estimation errors into wide CIs.

### 8. idea: Pin LLM judges to dated model snapshots and re-validate after prompt or model changes, since providers update floating aliases silently.
file: `skills/validate-evaluator/SKILL.md`
> - **Pin exact model versions** for LLM judges (a dated snapshot id like `<model>-<YYYY-MM-DD>`, not a floating alias). Providers update models without notice, causing silent drift.
> - **Re-validate** after changing the judge prompt, switching models, or when production confidence intervals widen unexpectedly.

### 9. idea: Generate synthetic eval inputs in two steps: tuples over failure-targeted dimensions, then a separate prompt turning each tuple into a query; single-step generation gives repetitive phrasing.
file: `skills/generate-synthetic-data/SKILL.md`
> Use a separate prompt for this step. Single-step generation (tuples + queries together) produces repetitive phrasing.
file: `skills/generate-synthetic-data/SKILL.md`
> - **Unstructured generation.** Prompting "give me test queries" without the dimension/tuple structure produces generic, repetitive, happy-path examples.

### 10. idea: Evaluate RAG retrieval and generation separately; optimise first-pass retrieval for Recall@k since an LLM can ignore noise but cannot generate from missing content.
file: `skills/evaluate-rag/SKILL.md`
> Prioritize recall for first-pass retrieval. LLMs can ignore irrelevant content but cannot generate from missing content.
file: `skills/evaluate-rag/SKILL.md`
> - Using a single end-to-end correctness metric without separating retrieval and generation measurement.

### 11. idea: Write agent skills as directives rather than wisdom, cutting general knowledge the agent already has; keep files under 500 lines with references one level deep, and test with a fresh agent.
file: `meta-skill.md`
> The agent needs to be told what to do, not why.
file: `meta-skill.md`
> Only include information the agent wouldn't already know.
file: `meta-skill.md`
> ### Keep files under 500 lines.
>
> If a skill exceeds this, split reference material into separate files one level deep. Do not nest references (skill.md -> ref.md -> detail.md).
file: `meta-skill.md`
> After writing or revising a skill, test it by using it with a fresh agent instance on a realistic task. The author knows too much context.

### 12. instance: Human trace-review UIs show the full trace (tool calls, retrieved context, reasoning) collapsed by default, with binary Pass/Fail plus free-text notes and no predefined tags in the first build. (unmeasured)
file: `skills/build-review-interface/SKILL.md`
> - **Show the full trace.** Include all intermediate steps (tool calls, retrieved context, reasoning), not just the final output. Collapse them by default but keep them accessible.
file: `skills/build-review-interface/SKILL.md`
> - Binary Pass/Fail buttons as the primary action.
> - Free-text notes field for the reviewer to describe what went wrong (or right).
