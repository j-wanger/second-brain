---
url: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
title: "Demystifying evals for AI agents"
publisher: "Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe)"
published: "Jan 9, 2026"
fetched: 2026-11-24
source_type: engineering-blog
method: web research wave 1 (review/lenses/web/wave1.json); every quote re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: Demystifying evals for AI agents (Anthropic (Mikaela Grace, Jeremy Hadfield, Rodrigo Olivares, Jiri De Jonghe), Jan 9, 2026).

## Items

### 1. instance: Anthropic advises starting an agent eval suite with 20-50 simple tasks drawn from real failures (bug tracker, support queue) and testing both directions of a behaviour, since one-sided evals create one-sided optimization.
url: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
> In reality, 20-50 simple tasks drawn from real failures is a great start.
> Converting user-reported failures into test cases ensures your suite reflects actual usage
> If you're already in production, look at your bug tracker and support queue.
> One-sided evals create one-sided optimization.
> this large effect size means small sample sizes suffice.
> a 0% pass rate across many trials (i.e. 0% pass@100) is most often a signal of a broken task
limits: Practitioner guidance from one vendor; no measured comparison of failure-sourced task sets against other task sets. The small-sample claim is conditioned on large effect sizes early in development.
decision: evaluation/8 (supports): Backs bad-runs-become-regression-cases; adds a Changes-when: small failure-derived sets suffice while effects are large, and should/should-not pairs avoid one-sided optimization.

### 2. instance: Anthropic reads a 0% pass rate over many trials (0% pass@100) as most often a broken task, not a very hard one.
url: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
> a 0% pass rate across many trials (i.e. 0% pass@100) is most often a signal of a broken task
limits: Practitioner heuristic, no measurement given.
decision: evaluation/9 (condition): Marks where an outcome-based difficulty reading stops being difficulty: at zero passes, suspect the task before labelling it hardest.
