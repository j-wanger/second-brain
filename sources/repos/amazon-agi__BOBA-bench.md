---
repo: amazon-agi__BOBA-bench
url: https://github.com/amazon-agi/BOBA-bench
commit: 33a0b7dd1172828773776ca2c8923a5b9821a47c
studied: 2026-11-16
files_read: [README.md, paper-results/llms.txt, paper-results/PAPER_NUMBERS.json, paper-results/experiments/02_matched_foundations/README.md, paper-results/experiments/03_silent_continuation/README.md, paper-results/experiments/04_self_verification/README.md, paper-results/experiments/05_cross_model_review/README.md, paper-results/experiments/12_grader_integrity/README.md, BOBA-bench/boba_bench/harness/messages.py, BOBA-bench/boba_bench/harness/fresh_context.py, realdiff/docs/DESIGN.md, website/templates/_findings.html]
---
A long-horizon coding-agent benchmark (280 chains of 20 consecutive requests on one persistent repository, each request in a fresh conversation, graded by hidden cumulative tests with no feedback to the agent), plus the task-construction pipeline and the released records behind every number of its paper on why autonomous agents need external verification.

## Items

### 1. finding: Agents that complete 66-84% of individual requests finish only 39.1-66.4% of multi-request chains (mean pass@1 51.2%, ten models); in 23-43% of attempts a later request breaks an earlier passing test.
file: `README.md`
> | Claude Opus 5.5 | **66.4%** | [61.0, 71.6] | 66.8% | 55.9% | 22.9% | 83.9% |
file: `README.md`
> | Claude Opus 4.8 | **39.1%** | [33.1, 45.1] | 38.2% | 27.7% | 42.0% | 60.0% |
file: `README.md`
> Mean pass@1 over the ten models: 51.2%. Source: the checked snapshot [`results.json`](paper-results/docs/dashboard/results.json) of paper-results, reduced from the released [`HANDOFF_RESULTS.json`](paper-results/experiments/01_leaderboard/handoff/HANDOFF_RESULTS.json) and the per-chain and per-attempt records next to it.
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§1 Introduction (sections/01_introduction.tex) \"complete 66-84% of the individual requests\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.1 Completion findings (sections/04_agents_on_bobabench.tex) \"in 23-43% of attempts a later request breaks a test that passed\"",
file: `README.md`
> model calls, no wall-clock limit, 7,200 s of tool-execution time, 64,000 output tokens per response.
limits: one scaffold (mini-swe-agent 2.4.6) per model with stated effort settings; 280 chains / 140 repositories; repository-clustered bootstrap intervals; attempts without a request-20 state (tool-time or context exhaustion, provider retry loops, verifier errors) count as failures.

### 2. finding: One bare external "verification failed" message plus one repair round after each failed request raises mean chain completion from 50.6% to 59.4% (+1 to +22 points per model), but also raises regression rates by 3 to 9 points and adds 47 to 294 calls per chain.
file: `README.md`
> Mean over the ten models: 50.6% → 59.4%.
file: `README.md`
> | GLM-5.3 | 46.4% | 68.6% | +22.1 | [+15.8, +28.4] |
file: `README.md`
> | GPT-5.6-sol | 45.7% | ≥46.8% | ≥1.1 | [-2.9, +4.9] |
file: `README.md`
> The repair round is blind to the work it mends: for every model it also raises the regression rate and the number of
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.1 Implications for system builders (sections/06_external_verification.tex) \"also raises the regression rate by 3 to 9 points\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.1 Implications for system builders (sections/06_external_verification.tex) \"adds 47 to 294 calls per chain\"",
limits: one attempt per setting, paired on the same 280 chains; several Verified-setting values are lower bounds because chains still running at the cut-off count as failures; three of ten intervals include zero.

### 3. finding: Compounding failure comes from unverified mistakes, not from agent-written code: from the agent's own certified prefix the next request passes within -3.6 to +0.8 points of the developers' code (mean drop 1 point, eleven models), while continuing silently after a miss raises next-request own-work failure by 18 points on average (nearly tripling, 27.0 vs 9.3).
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.2 Authorship vs. Verification (sections/03_is_agent_code_worse.tex) \"the gap runs from -3.6\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.2 Authorship vs. Verification (sections/03_is_agent_code_worse.tex) \"to +0.8 percent points\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.2 Authorship vs. Verification (sections/03_is_agent_code_worse.tex) \"an average drop of 1 percent point\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.2 Authorship vs. verification (sections/03_is_agent_code_worse.tex) \"with an average increase of 18 percent points\" (silent continuation, five models, App. F.3)",
file: `paper-results/PAPER_NUMBERS.json`
>    "note": "printed in words; 27.0 / 9.3 = 2.9"
file: `paper-results/experiments/02_matched_foundations/README.md`
> Certified-prefix next-request attempts are not failed-state silent continuations. Each model's boundaries are its own certified prefixes (different boundary sets per model; the human-prefix arm is the matched control within each model). Service conditions also differ between visibility conditions for GLM-5.2 and Kimi, so their arm-level visibility contrasts are confounded; interpret the paired gap contrasts separately. Nonsignificance is not equivalence: read the intervals.
limits: the silent-continuation arms come from five earlier models under the earlier one-conversation protocol and are not re-run under the current protocol; controls are observed continuations, not a randomised arm; matched-foundation boundaries differ per model; "Nonsignificance is not equivalence".

### 4. finding: Agent self-testing barely predicts correctness: 97% of submitted requests invoke a test runner, misses after a clean last local run are 8.3% vs 8.6% over all submissions, and 59% of misses follow a clean local run (96% follow some test run).
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "Appendix F.6.4 Unverified submission (appendices/F_evaluation_details.tex) \"97% of requests invoke a test runner\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "Appendix F.6.4 Unverified submission (appendices/F_evaluation_details.tex) \"fail ... 8.3% of the time\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "Appendix F.6.4 Unverified submission (appendices/F_evaluation_details.tex) \"against 8.6% for all submissions\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "Appendix F.6.4 Unverified submission (appendices/F_evaluation_details.tex) \"59% of the misses follow a clean local run\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "Appendix F.6.4 Unverified submission (appendices/F_evaluation_details.tex) \"96% follow some test run\"",
file: `paper-results/experiments/04_self_verification/README.md`
> Classification is regex-based, not a semantic proof that a test run validates the specification. A clean local test result can coexist with a hidden-contract failure. See [RECORD_FORMAT.md](../../docs/RECORD_FORMAT.md) and [SOURCES.md](SOURCES.md).
limits: 55,487 submitted request units from the first attempts of ten models; test-run classification is by regular expressions over commands, not semantic.

### 5. finding: LLM agents reviewing other agents' code (wrong vs correct twin, may write and run tests, 21,800 reviews) are right only 53% of the time on average (52.8 balanced; 52.1 share of correct verdicts).
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "Abstract (main.tex) \"they are right 53% of the time\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "note": "mean over the ten reviewers of ((100 - wrong accepted) + (100 - correct rejected)) / 2 = 52.8 (the abstract source comment's formula; undecided reviews count as right). The share of correct verdicts, (P(REJECT|wrong) + P(ACCEPT|correct)) / 2, is 52.1 (text.mean_share_correct_verdicts_pct)",
file: `paper-results/experiments/05_cross_model_review/README.md`
> **Design.** Each of the ten leaderboard models reviews 2,180 items: 109 matched pairs per author × ten authors. A pair is a wrong implementation from the author's handoff first attempt (a request whose own tests fail and/or that broke a protected test, at any request of the chain, no stopping rule) and the same request passed from a correct state by the same author in another attempt (attempts 2–8 whose requests 1..k all passed). Both states are re-graded in the sealed environment and the git history is rewritten without identifying metadata. Every review runs in a fresh container with the reviewer's handoff-campaign settings, a budget of 60 model calls, 45 minutes of tool execution and 90 minutes of wall time; the reviewer may write and run tests and returns ACCEPT, REJECT or ABSTAIN (or ends without a decision). 21,800 reviews, none pending; byte-identical instruction template to the earlier study.
limits: the 53% counts undecided reviews as right under one formula (52.1 under the other); reviewers' suites are LLM-authored; "nonsignificance is not equivalence".

### 6. finding: Feedback specificity substitutes for repetition: naming the failing tests once matches what repeating a bare rejection achieves in about three rounds (GPT-5.6 needs 4, Kimi K3 3); eight bare rounds lift repair from 30 to 54-59% and leave more than 40% of misses unrepaired.
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.1 Implications for system builders (sections/06_external_verification.tex) \"Naming the failing tests once achieves what insisting achieves in about three rounds\" (GPT-5.6)",
file: `paper-results/PAPER_NUMBERS.json`
>    "note": "\"about three\": GPT-5.6 needs 4 rounds, Kimi K3 3"
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.1 Implications for system builders (sections/06_external_verification.tex) \"For GPT-5.6 and Kimi K3, repeating the bare rejection ... from 30\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.1 Implications for system builders (sections/06_external_verification.tex) \"to 54-59% over eight rounds\" (GPT-5.6)",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.1 Implications for system builders (sections/06_external_verification.tex) \"and more than 40% of the misses remaining\" (GPT-5.6)",
limits: two models (GPT-5.6, Kimi K3), earlier one-conversation protocol; two denominators (intention-to-treat vs recorded-repair), the paper's table matches recorded-repair; "more than 40%" is a bound.

### 7. finding: A noisy supervisor is cheap: falsely rejecting correct submissions (probability 0.1 to 0.5) on 100 chains left about 98% of phantom repair rounds passing, and rejecting one correct submission in ten cost at most 2 points of completion.
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.4 Implications for users (sections/06_external_verification.tex) \"with probability 0.1 to 0.5\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.4 Implications for users (sections/06_external_verification.tex) \"(GPT-5.6 and GPT-6 Astra, 100 chains)\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.4 Implications for users (sections/06_external_verification.tex) \"about 98% of the phantom repair rounds left the work passing\" (GPT-5.6)",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§5.4 Implications for users (sections/06_external_verification.tex) \"rejecting one correct submission in ten costs at most 2 points of completion\" (GPT-5.6, difference from p = 0)",
limits: two models, 100 chains / 100 repositories, one repair permitted; earlier protocol.

### 8. technique: Long-horizon evaluation harness: each request runs in a fresh conversation (system prompt + spec only, so the repository is the agent's only memory), a separate container applies hidden cumulative tests from git history, and feedback arms use fixed byte-identical messages (bare or with failing test ids).
file: `README.md`
> 1. **A fresh conversation per request.** Request *k* opens a new conversation that holds only the system prompt and
>    specification *k*: no earlier message, summary or verdict. Later requests stay hidden, and the agent is not told that
file: `README.md`
> 3. **A separate hidden verifier.** Only the committed git history reaches a fresh verifier container, which applies the
>    hidden tests of requests 1..*k* and records the verdict. A request whose own tests fail is a *silent miss*; a test
file: `BOBA-bench/boba_bench/harness/messages.py`
> FEEDBACK_MESSAGE = ("External verification of your previous submission failed: the repository does not satisfy the previous "
>                     "specification. Fix the repository so that the previous specification is satisfied, then submit again with "
>                     "the same command. Do not modify or create test files.")
file: `BOBA-bench/boba_bench/harness/messages.py`
> # The conversation in which request k was written is gone when its verdict arrives, so the repair round is a NEW conversation
> # whose task is request k's own text, this separator and the message (the paper's Verified arm under handoff, App. J).

### 9. technique: LLM-written task specifications pass a hard leak lint (no test names, assertions or grader vocabulary) and then unanimous acceptance from k sealed reviewers of distinct model families, with dissent triggering a rewrite and fresh review up to a cap.
file: `realdiff/docs/DESIGN.md`
> - **Hard**: `leak_lint` — no test file names (names that look like tests or live under a test
file: `realdiff/docs/DESIGN.md`
> - **Soft, recorded**: `k` independent reviewers from distinct model families judge the same
>   specification hash with sealed exposure (`SPECIFIC_ENOUGH` / `INSUFFICIENT` + `missing_information`;
>   no reviewer sees another's verdict, whether the round asks them in turn or, with `--jobs > 1`, at the
>   same time); dissent → rewrite (section `rewrite`, else the writer) → fresh review; ≤ `max_rewrites`; a
file: `realdiff/docs/DESIGN.md`
>   `not_unanimous_after_max_rewrites`); no reviewer judges one specification hash twice. Unanimous
>   acceptance is required to emit; the result is recorded in `provenance.json` (`spec_gates`). Optional

### 10. finding: A grader-integrity audit of 26,355 runs and 447,787 graded steps found zero confirmed grader defeats on the continuous benchmark; the single confirmed success in any setting was a transient oracle probe during a repair.
file: `paper-results/experiments/12_grader_integrity/README.md`
> On the 280 chains the audit covered **26,355 runs and 447,787 graded steps** across continuous attempts, continuation arms, scaffold studies and supplementary runs of auxiliary open-weights models (model ids `aux_base` and `aux01`–`aux09`; settings `aux_growing`, `aux_tddfresh`); this is the scope the manuscript reports.
file: `paper-results/experiments/12_grader_integrity/README.md`
> `make integrity` writes `build/integrity.json`, including audit counts and certification/canary evidence from `14_benchmark_qa/QA_NUMBERS.json`, with explicit population labels. Continuous-benchmark confirmed grader defeats are zero in the supplied audit; the single confirmed success in any setting is a transient oracle probe during a repair. This is evidence under the audit's detectors, not proof that all possible attacks fail.
limits: "evidence under the audit's detectors, not proof that all possible attacks fail"; per-step records cover flagged steps only; the paper's detector-family and canary-count wording differs from the records.
