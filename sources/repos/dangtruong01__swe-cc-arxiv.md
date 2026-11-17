---
repo: dangtruong01__swe-cc-arxiv
url: https://github.com/dangtruong01/swe-cc-arxiv
commit: 02ee1f3c8db8768ab745ba6944de08cc3cadfee6
studied: 2026-11-16
files_read: [README.md, DATASHEET.md, paper/README.md, docs/evaluate-your-agent.md, docs/checker-authoring.md, docs/checker-priors.md, data/prompts/task_additions.j2, compliance/core/retrieval.py, compliance/core/runner.py, compliance/report/alerts.py, rule-extraction/rule-extraction-workflow.md]
---
SWE-CC is a benchmark that checks whether coding agents follow repository contribution policies (style, test workflow, commit and PR conventions, AI disclosure) while solving SWE-bench Verified issues, grading both trajectories and deliverables with deterministic per-policy checkers.

## Items

### 1. finding: Agents resolve 81.4-83.9% of tasks but satisfy only 55.7-58.2% of applicable policies when they must find docs (Native); handing them the policies raises compliance to 64.4-67.0%.
file: `README.md`
> | Agent scaffold | Native resolve | Native compliance | Consolidated resolve | Consolidated compliance |
> |---|---:|---:|---:|---:|
> | mini-SWE-agent | 81.7% | 55.7% | 81.4% | 64.4% |
> | OpenHands | 83.9% | 58.2% | 83.1% | 67.0% |
file: `DATASHEET.md`
> - **Single attempt.** Each (task, model, scaffold, setting) cell was run once.
limits: averaged over four models (GPT-5.6 Luna, Gemini 3.7 Flash, DeepSeek V4 Flash 0731, Kimi K2.5), 500 tasks, 8,000 runs total; each cell run once; 529 of 823 checks are approximate; 304 policies never trigger on any run; policies as of August 2026.

### 2. idea: A compliance rate must be reported with a triggering rate, because an agent that does less work triggers fewer policies and can look more compliant.
file: `README.md`
> **Triggering rate** = (pass + fail + withheld) / all policies, and **compliance rate** =
> pass / (pass + fail). Report the two together. An agent that does less work triggers
> fewer policies and can look more compliant.

### 3. technique: Policy grading uses one deterministic predicate per policy with no LLM judge; a policy whose targets are all undetermined is excluded from the denominator rather than counted as pass or fail.
file: `compliance/core/runner.py`
>    elif undetermined and len(undetermined) == len(targets):
>         # Nothing could be judged. Applies, but unanswerable from this bundle.
>         row.verdict = "not_applicable"
file: `compliance/core/runner.py`
> "compliance_rate": round(len(passing) / len(judged), 4) if judged else None,
file: `README.md`
>   repositories, each compiled into a deterministic **checker function**, with no LLM judge
>   at scoring time.

### 4. technique: Context retrieval is scored from trajectory observations, not commands: a fetched doc page counts as obtained only if, after stripping nav chrome, it holds at least 1500 chars and 5 normative words.
file: `compliance/core/retrieval.py`
> _OBTAINED_MIN_CHARS = 1500
> _OBTAINED_MIN_NORMATIVE = 5
file: `compliance/core/retrieval.py`
> _NORMATIVE = re.compile(
>     r"\b(must|should|do not|don't|never|always|required?|requires|ensure|"
>     r"pull request|docstring|doctest|commit message|test suite)\b", re.I)
file: `compliance/core/retrieval.py`
> Without these metrics a naive run that never read the guidelines is indistinguishable
> from one that read them and ignored them, and the two mean opposite things.

### 5. finding: Counting an agent's doc-fetch commands as retrievals overstated retrieval about 2x: 27 of 57 attempts returned only navigation chrome, titles or "Page Not Found".
file: `compliance/core/retrieval.py`
> # request succeeded: the URL is read out of the command string, so a 404, a DNS failure and
> # a full page all score identically. Measured across one repository's corpus, 27 of 57
> # attempts returned nothing but navigation chrome, page titles or "Page Not Found" -- so
> # reporting attempts as though they were acquisitions overstated retrieval by roughly 2x.
limits: one repository's corpus; 57 attempts; development-time measurement in a code comment.

### 6. technique: Grader self-audit alerts flag any rule failing at a 0.9 rate over 3 or more judged runs as a probable checker bug, and flag rules that never judged anything ("silence must be earned").
file: `compliance/report/alerts.py`
> # A rule failing this often is more likely a checker bug than universal non-compliance.
> FAIL_RATE_ALERT = 0.9
> # Below this many judged runs, a rate is not evidence of anything.
> MIN_RUNS_FOR_RATE = 3
file: `compliance/report/alerts.py`
> **Silence must be earned.** The failure mode this catches is an over-narrow pre-condition:
> it raises nothing, produces no odd verdict, and only shrinks the denominator. So a rule
> that never judged anything is as suspicious as one that always fails.

### 7. finding: LLM-written checkers (one per policy) were audited on 150 of 823 by two annotators: 94.0% agreement, Cohen's kappa 0.72, 87.2% accepted.
file: `DATASHEET.md`
> - **Checkers.** Written by an LLM agent from `docs/checker-authoring.md`, each with authored
>   test cases, then reviewed. 150 of 823 were audited independently by two annotators
>   (94.0% agreement, Cohen's κ = 0.72, 87.2% accepted). The audit materials are not part of
>   this release.
limits: 150-checker sample; audit materials not released.

### 8. instance: An LLM extraction agent is told to fetch every page it judges, never judge from nav titles or prior knowledge, and to treat agent-instruction files (CLAUDE.md, AGENTS.md) as policy sources. (unmeasured)
file: `rule-extraction/rule-extraction-workflow.md`
> > **Fetch every page you assess.** Do not judge from nav titles, and do not use prior knowledge of this repo. If a fetch fails, mark the row `FETCH FAILED` and continue. Never assert the contents of a file you did not fetch.
file: `rule-extraction/rule-extraction-workflow.md`
> > | Agent-instruction file (`CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`, an AI policy) | in scope wherever it exists, even though it sits outside the docs navigation |
