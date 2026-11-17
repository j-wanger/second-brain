---
repo: SohailTSM__Requirements-as-the-Oracle
url: https://github.com/SohailTSM/Requirements-as-the-Oracle
commit: 21575fadbe39f887c805facb848e6728a6822159
studied: 2026-11-16
files_read: [pretrained/STATUS.md, Plan/Decision_Log.md, Reports/Mid/PreTrained_Mid.tex, pretrained/results/tables/main.md, pretrained/results/tables/sweep.md, pretrained/results/tables/retrieval.md, pretrained/results/tables/precision.md, pretrained/agent/refine.py]
---
A student research project (built largely by Claude, with a decision log) for an LLM agent that writes REST API tests from vague natural-language requirements on RESTestBench, using a local Llama 3.1 8B, with one-component-at-a-time ablations of retrieval, architecture, refinement and judging.

## Items

### 1. idea: Refining a test by running it against a possibly buggy system and showing the model the output teaches it the bug: the model copies observed values into expected values ("bug adaptation").
file: `Plan/Decision_Log.md`
> - Why: in RESTestBench, refinement runs the test against the service (which may be buggy), shows the LLM what the service returned, and lets it rewrite the test. On vague requirements this costs 6–20 points: the LLM copies the buggy output into the expected values. Their prompts make it worse (the judge example encourages copying, judge feedback is not used in refinement, and the judge has no "this is an API bug" answer).

### 2. technique: Strengthen-only guard on refinement: locked meaning checks are restored if changed or dropped, and any new or changed expected value equal to a value seen in the last responses is rejected (except spec-documented status codes).
file: `pretrained/agent/refine.py`
> def guard(old_plan: dict, new_plan: dict, report: dict, spec_codes: set[str],
>           spec_problems=None) -> tuple[dict, list[dict]]:
>     """Strengthen-only guard + value-copy detector.
> 
>     - Locked (meaning) checks are restored exactly if the new plan changed or dropped them.
>     - New or changed expected values equal to a value seen in the last responses are rejected
>       (unless it is a status code documented in the spec, for format checks).
>     - Adding checks is allowed. Returns (guarded_plan, events)."""

### 3. technique: Evidence judge: a TEST_BUG verdict counts only if the judge quotes the requirement or spec; without a quote the verdict becomes API_BUG and the test is kept.
file: `pretrained/agent/refine.py`
> has_quote = "|" in raw or '"' in raw or "'" in raw
> return {"verdict": "TEST_BUG" if has_quote else "API_BUG", "reason": raw, "raw": raw,
>         "evidence_missing": not has_quote}
file: `Plan/Decision_Log.md`
> - Why: what the service returns is never evidence that an expectation is wrong. That rule is what separates our judge from RESTestBench's.

### 4. finding: With an 8B model, generating a structured JSON plan compiled deterministically to pytest caught 12.0% of planted bugs; raw pytest generation caught 0.0% (every test failed on the correct service, e.g. placeholder credentials).
file: `Reports/Mid/PreTrained_Mid.tex`
> Generation & raw pytest (no plan, no compiler) & 0.0 & \down{$-$12.1} & --\\\midrule
file: `Reports/Mid/PreTrained_Mid.tex`
> \item \textbf{The structured plan is essential.} With raw pytest generation every test fails on the correct service (0\%). The model writes placeholder credentials such as \texttt{Bearer YOUR\_TOKEN}, which supports H3.
file: `Reports/Mid/PreTrained_Mid.tex`
> Default (3 runs) & adaptive retrieval, catalogue precision, plan + compiler, combined refinement, evidence judge & 12.0 & -- & 11.3\\\midrule
limits: FastAPI only, vague wording, 63 requirements, 141 planted bugs; single runs per variant, default 3 runs (sd 1.3); Llama 3.1 8B Q4_K_M; mid-project report, to be confirmed in finals

### 5. finding: A fixed pipeline beat agentic control flow with an 8B model: single ReAct agent with tools 5.0% (−7.1), multi-persona + blackboard 3.5% (−8.5), vs the 12.0% pipeline default; the model wrote tool calls as plain text or stopped early.
file: `Reports/Mid/PreTrained_Mid.tex`
>  & single ReAct agent with tools & 5.0 & \down{$-$7.1} & 6.5\\
>  & multi-persona + blackboard & 3.5 & \down{$-$8.5} & 5.2\\\midrule
file: `Reports/Mid/PreTrained_Mid.tex`
> \item \textbf{Pasting the whole specification hurts} ($-$5.0), as does handing control to a single ReAct agent or a blackboard ($-$7 to $-$8.5). The 8B model often writes tool calls as plain text or stops early.
file: `Reports/Mid/PreTrained_Mid.tex`
> Default (3 runs) & adaptive retrieval, catalogue precision, plan + compiler, combined refinement, evidence judge & 12.0 & -- & 11.3\\\midrule
file: `Plan/Decision_Log.md`
> - Why: the sweep question is whether a single agent that chooses its own order of steps beats a fixed pipeline. Enforcing the rules inside the tools keeps that comparison about control flow, so this variant cannot win by bypassing the guard.
limits: FastAPI vague, 63 requirements, single runs; Llama 3.1 8B; differences within about ±2.5 points treated as noise; preliminary (mid report)

### 6. finding: Retrieval beats the whole spec in context: full specification instead of top-5 retrieval scored 7.1% (−5.0); dense retrieval 16.3% (+4.3).
file: `Reports/Mid/PreTrained_Mid.tex`
> Retrieval & dense & 16.3 & \up{+4.3} & 13.6\\
file: `Reports/Mid/PreTrained_Mid.tex`
>  & full specification (no retrieval) & 7.1 & \down{$-$5.0} & 12.4\\\midrule
limits: FastAPI vague, single runs; Llama 3.1 8B with 24k context; preliminary

### 7. finding: The 8B LLM judge always blamed the API (17/17 rounds for theirs, 36/36 for B3), and removing the judge scored +5 points.
file: `Reports/Mid/PreTrained_Mid.tex`
> \textbf{The 8B judge always blames the API} (ours 17/17 rounds, B3 36/36). & The sweep tests ``no judge''; it scores +5 points, so the final configuration will likely drop or change the judge.\\
limits: Llama 3.1 8B; single sweep run per variant; preliminary

### 8. finding: A cross-encoder reranker trained on short queries hurt long requirements (precise C@5 0.573 vs 0.798 for plain hybrid) while matching on short ones; reranking only requirements of 30 words or fewer matched the best variant on both.
file: `Plan/Decision_Log.md`
> - Checked on all 106 requirements afterwards (`scripts/retrieval_non_auth.py`, which reproduces the earlier non-auth numbers exactly): adaptive matches the best variant on both wordings, vague C@5 0.809 (= hybrid_rerank; hybrid 0.730) and precise C@5 0.798 (= hybrid; hybrid_rerank 0.573).
file: `Plan/Decision_Log.md`
> **D-78 · Default retrieval = "adaptive": rerank short requirements only (≤ 30 words)** (closes the open question in D-24) — Claude · default
limits: threshold chosen on FastAPI only (D-55); 106 requirements, non-auth operations, offline retrieval metrics

### 9. finding: Run-to-run noise is large: the same logic scored 21–64% on a 5-requirement smoke test, and the default configuration scored 13.5 / 11.3 / 11.3% on 63 requirements (sd 1.3).
file: `Reports/Mid/PreTrained_Mid.tex`
> \textbf{Large run-to-run noise.} The same logic scored 21--64\% on a 5-requirement smoke test. & The sweep uses all 63 requirements, the default runs 3 times, and differences are judged against that spread; finals use 3 runs and paired tests.\\
file: `Reports/Mid/PreTrained_Mid.tex`
> The default ran 3 times to measure noise: 13.5 / 11.3 / 11.3\% (mean 12.0, sd 1.3). Differences within about $\pm$2.5 points are therefore treated as noise.
limits: Llama 3.1 8B Q4_K_M; 3 runs of the default

### 10. finding: The eval harness silently skipped one of three services in every run while exiting normally, so a reported 35.0% covered only two services; fixed by making a run with no evaluation file for a requested service fail.
file: `Plan/Decision_Log.md`
> - Found: in every run, including the first B1 precise run, the harness skipped NestJS with "Service unreachable" and still exited normally. Our launcher recorded `status: ok`, so the queue treated 9 NestJS jobs as done. **The B1 "35.0%" reported last night covers FastAPI and TodoApp only.**
file: `Plan/Decision_Log.md`
> - Fixes: (1) our launcher wraps the harness's health check so it polls for up to 3 minutes, a monkeypatch from outside the harness like D-18; (2) a run with no evaluation file for a requested service now ends with an error status and exit code 1, so the queue retries it; (3) the 9 false "ok" runs were re-opened.
limits: one project's harness; observed outcome, no rate

### 11. instance: Validate the evaluation environment before scoring the agent: hand-written reference tests ran on every service and caught all planted bugs, so failures point at the LLM side. (unmeasured)
file: `Plan/Decision_Log.md`
> - Why: they have hand-written reference plans (the executor passes all 10 reference plans and catches 26/28 bugs), and together they cover create, read, update, delete and authorization. A failure therefore points at the LLM side, not the executor.

### 12. instance: Static lint of the LLM's plan against the spec, with one repair round before any execution, because errors found without calling the system can never teach the model a bug. (unmeasured)
file: `Plan/Decision_Log.md`
> **D-29 · Lint and one static repair round before the first run** — Claude · fixed
> - Decision: the plan is checked against the spec (unknown operations, missing path parameters, setup steps that act on random ids, undefined actors, references to later steps, checks that compare a field with itself, and others) and sent back to the LLM once.
> - Why: these errors can be found without calling the service, so fixing them can never teach the model a bug.
