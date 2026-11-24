---
id: evaluation/1
theme: evaluation
question: Where do evaluators and eval tasks come from?
principle: 'Build evals from read failures: categorise real failed runs, fix plain bugs directly, and turn remaining failure categories into evaluators, regression tasks and failure-targeted synthetic inputs.'
check: 'Inspect the eval documentation, the list of automated evaluators and the task list with each task''s recorded origin. PASS: a written failure taxonomy with per-category counts drawn from real failed traces exists; every evaluator names one category from it that remained after plain bugs were fixed; and the suite holds both re-runnable cases from real failed runs and synthetic inputs built over named failure dimensions. PARTIAL: the taxonomy exists but counts are missing, some evaluators map to no category, or one of the two task kinds is missing. GAP: no taxonomy drawn from real failed traces exists, or tasks come only from model-generated queries or hand-picked cases.'
status: proposed
ideas:
- error-analysis-before-evaluators
- label-first-unrecoverable-step
- separate-retrieval-from-use
- bad-runs-become-regression-cases
- structured-synthetic-eval-inputs
loose: []
from:
- evaluation/1
- evaluation/2
audit: passes
---
**Default:** Build evals from read failures: categorise real failed runs, fix plain bugs directly, and turn remaining failure categories into evaluators, regression tasks and failure-targeted synthetic inputs. Note each failed trace's first error, group the notes into a few named categories and count them; to diagnose one run, label the earliest step it never recovers from (a hypothesis until labeller agreement is measured) and, for missing information, check whether the agent found it before whether it used it. A plain bug (a code defect one trace reproduces, such as a wrong tool path) is fixed on its first occurrence and is not a failure category; the second-occurrence trial of [decision: "What triggers a harness change, and where is the fix made?"] covers only the categories that remain. Keep each real failure as a re-runnable case, and generate synthetic inputs as tuples over the named failure dimensions, not by asking a model for test queries.
**Why:** Checks built from unconfirmed failure reports flagged correct items, and most action faults are fallout from earlier errors, so a symptom label sends the fix to the wrong place. Unstructured generation gives generic, happy-path cases.
**Changes when:** None known yet. Paths real runs seldom reach are covered by [decision: "How are recovery and handoff paths that real runs seldom reach evaluated?"].

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
