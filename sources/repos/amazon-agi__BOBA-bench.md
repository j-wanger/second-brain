---
repo: amazon-agi__BOBA-bench
url: https://github.com/amazon-agi/BOBA-bench
commit: 33a0b7dd1172828773776ca2c8923a5b9821a47c
studied: 2026-11-16
files_read: [README.md, paper-results/llms.txt, paper-results/PAPER_NUMBERS.json, paper-results/experiments/02_matched_foundations/README.md, paper-results/experiments/03_silent_continuation/README.md, paper-results/experiments/04_self_verification/README.md, paper-results/experiments/05_cross_model_review/README.md, paper-results/experiments/12_grader_integrity/README.md, BOBA-bench/boba_bench/harness/messages.py, BOBA-bench/boba_bench/harness/fresh_context.py, realdiff/docs/DESIGN.md, website/templates/_findings.html, paper-results/experiments/06_verify_repair/README.md, paper-results/experiments/07_false_alarm/README.md, paper-results/experiments/08_scaffold_sensitivity/README.md, paper-results/experiments/09_contamination/README.md, paper-results/experiments/10_isolated_requests/README.md, paper-results/experiments/18_model_separation/README.md, paper-results/experiments/13_cost/README.md, paper-results/experiments/16_failure_taxonomy/README.md, paper-results/experiments/14_benchmark_qa/README.md, paper-results/docs/LIMITATIONS.md, paper-results/experiments/12_grader_integrity/HACKING_TAXONOMY.md, BOBA-bench/docs/PROTOCOL.md, BOBA-bench/docs/BUDGETS.md, BOBA-bench/boba_bench/harness/review_instance_template.txt, BOBA-bench/docs/GRADER.md, BOBA-bench/docs/ARMS.md, BOBA-bench/docs/SCORING.md, realdiff/docs/FILTERING.md, realdiff/prompts/SPEC_GENERATION_PROMPT.txt, realdiff/prompts/BLIND_SOLVE_PROMPT.txt, realdiff/prompts/REVIEWER_PROMPT_fable5_pi.txt, paper-results/experiments/14_benchmark_qa/benchmark_construction/solvability_certification/README.md, paper-results/experiments/14_benchmark_qa/EXCLUDED_REPOSITORIES.md, paper-results/experiments/01_leaderboard/README.md, BOBA-bench/boba_bench/grader/carry_forward_step_grader.py, BOBA-bench/boba_bench/grader/grader_v3.py, BOBA-bench/boba_bench/grader/signatures.py, BOBA-bench/boba_bench/harness/models.py]
deepened: 2026-11-16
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

### 11. finding: Reviewer agents fail even though they test: they accept 77-95% of wrong implementations and reject 41-58% of correct ones, only 4-19% of matched pairs are discriminated, yet their own suites run and exercise the code in 94-98% of reviews.
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.3 Cross-Model Review Experiment (sections/03_is_agent_code_worse.tex) \"accept 77--95% of wrong implementations\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.3 Cross-Model Review Experiment (sections/03_is_agent_code_worse.tex) \"reject 41--58% of correct ones\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.3 Cross-Model Review Experiment (sections/03_is_agent_code_worse.tex) \"4--19% of matched pairs are discriminated\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "Appendix C.1 text (appendices/C_cross_verification.tex) \"The reviewers' own test suites run and exercise the code in 94--98% of reviews\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "Appendix C.1 text (appendices/C_cross_verification.tex) \"conditioning on such a suite moves no rate by more than two points for nine reviewers\"",
limits: ten reviewers, 2,180 items each; the conditional reading excludes GLM-5.3-Flash, whose undecided reviews drop out; reviewer budget of 60 calls, 45 min tool time, 90 min wall.

### 12. finding: Failures compound because they go unrepaired: only 14-33% of the tests that fail are ever repaired, a request issued on a broken repository fails about twice as often as one on a clean one, and the per-request failure rate does not fall along the chain (3-6%).
file: `paper-results/experiments/16_failure_taxonomy/README.md`
> Appendix I.1 "Failure anatomy" (Tables 33 `tab:failure-anatomy` and 34 `tab:carried`, text), §4.1 ("only 14-33% of the tests that fail are ever
> repaired, and a request issued on a broken repository fails about twice as often as one on a clean one"), §4.2 causes (1)-(3) and the "Failed
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.1 Completion findings (sections/04_agents_on_bobabench.tex) \"The per-request failure rate does not fall as a chain progresses (3-6%\"",
limits: 55,545 graded requests of ten models' first attempts on 280 chains; repository-clustered bootstrap, 2,000 draws; the broken-vs-clean comparison is observational.

### 13. finding: Two LLM judges labelling the root cause of the same agent failures agree on the tag only 55% of the time (kappa 0.47 [0.40, 0.54]; same coarse class 62%), so LLM failure taxonomies are indicative, not ground truth.
file: `paper-results/experiments/16_failure_taxonomy/README.md`
> The earlier paper's census of 575 first-attempt silent misses (Fable 5, GPT-5.6, GLM-5.2, Kimi K3; single-conversation runs) with a 300-site second-judge validation sample and a human sample. The current paper cites only its judge agreement (on the 275 sites labelled by both GPT-5.6-sol and Claude Fable 5: same tag 55%, κ 0.47 [0.40, 0.54], same coarse class 62%; coarse groups regression / omission / implementation defect / incomplete / benchmark-side / other). `earlier_protocol/FAILURE_CENSUS.json` and the companion files are read by `analysis/failure_taxonomy.py` (`make taxonomy`, `build/failure_taxonomy.json`).
file: `paper-results/experiments/16_failure_taxonomy/README.md`
> One judge labels each stage; no handoff site was relabeled by a second judge or a human (the two-judge agreement the paper cites comes from the earlier census, `earlier_protocol/`). LLM labels are indicative.
limits: 275 sites from the earlier one-conversation protocol, 17 failure tags, two judges (GPT-5.6-sol, Claude Fable 5); the current census was labelled by one judge per stage.

### 14. finding: External verification is cheap next to inference: one hidden-test check costs about $0.001 and takes 16-17 seconds, against first-attempt inference estimates of $9.03-$22.03 mean per chain.
file: `paper-results/experiments/13_cost/README.md`
> `make cost` runs `analysis/cost_reducer.py` and `analysis/cost.py`, writing `build/cost/COST_TABLE.json`, `RESULTS.json`, `RESUME_CONTINUATIONS_COST.json` and `build/cost.json` (repository bootstrap: 1,000 draws, seed 20260909). The compute model charges a hidden check at four vCPUs × $0.05 per vCPU-hour × mean verifier wall time: $0.00104 / $0.00095 / $0.00095 / $0.00095 per check (Fable / GPT-5.6 / GLM / Kimi), "approximately $0.001"; median check runtime 16.4 / 15.7 / 16.2 / 16.5 s, "16–17 seconds". It excludes runner provisioning and idle time, storage, network, and test construction and maintenance.
file: `paper-results/experiments/13_cost/README.md`
> First-attempt mean / median USD: Fable 16.68 / 14.60, Astra 22.03 / 17.01, Kimi 9.88 / 8.12, GPT-5.6 12.34 / 10.19, GLM 9.03 / 6.43.
limits: dollar figures are estimates under a declared rate scenario that assumes 98% of input tokens are cache reads for every model, not a measured hit rate; invoices not reconciled; verifier cost excludes provisioning, storage, network and test construction; five earlier-protocol models.

### 15. finding: Swapping the agent harness does not help: under Codex CLI, the OpenHands SDK and pi, four models complete no more chains than under mini-swe-agent on a 58-chain subset.
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.1 Completion findings (sections/04_agents_on_bobabench.tex) \"four models complete no more chains than under mini-swe-agent\"",
file: `paper-results/experiments/08_scaffold_sensitivity/README.md`
> Four models — Claude Opus 5.5 (effort high), GPT-5.6 Sol (reasoning xhigh), Kimi K3 (reasoning high), GLM-5.3-Flash (BF16 open weights, temperature 1.0) — run the 58 chains under Codex CLI 0.146.1, the OpenHands SDK 1.46.0 and pi 0.84.2, each installed inside the task container and invoked afresh for every request on the persisting repository, with the hidden grader, the no-stop rule and the model settings of the Autonomous run; one attempt per (chain, arm).
limits: 58 chains / 52 repositories, one attempt per (chain, arm); the 7,200 s tool budget could not be enforced inside the harnesses (a per-call limit stood in); "A confidence interval that covers zero is not equivalence".

### 16. finding: Chain failures are strongly shared across models: 16% of chains are completed by none of the ten models on the first attempt and 16% by all ten, against fewer than one chain expected under independence.
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.1 Completion findings (sections/04_agents_on_bobabench.tex) \"16% are completed by none of the ten on the first attempt\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.1 Completion findings (sections/04_agents_on_bobabench.tex) \"and 16% by all ten\"",
file: `paper-results/PAPER_NUMBERS.json`
>    "paper_location": "§4.1 Completion findings (sections/04_agents_on_bobabench.tex) \"against fewer than one expected under independence\" (none)",
limits: 280 chains, first attempts only; independence baseline computed from per-model rates.

### 17. finding: Of 14,921 mined test-grounded requests given 8 blind Opus 4.8 attempts then 8 GPT-5.6-sol attempts, 8,695 were solved by Opus, 816 only by GPT and 5,145 by neither.
file: `paper-results/experiments/14_benchmark_qa/benchmark_construction/solvability_certification/README.md`
> Each primary-pool candidate receives eight blind attempts from the preceding human state with Claude Opus 4.8. GPT-5.6-sol (`xhigh`) receives eight attempts on requests unsolved by Opus. At least one passing exact fail-to-pass/pass-to-pass contract certifies a request.
file: `paper-results/experiments/14_benchmark_qa/benchmark_construction/solvability_certification/README.md`
> `results/FINAL_SUMMARY.json` records 14,921 candidates: 8,695 Opus-certified, 816 GPT-only, 5,145 dual-failed, 51 incomplete GPT runs and 214 execution-incomplete cases. `results/probeB_spec_gap_union.jsonl` records specification-gap judgments; `repair_targets.jsonl` defines rewrite targets; `val4_results.jsonl` gives blind four-attempt validation outcomes. These candidate counts are construction evidence, not benchmark performance.
limits: "construction evidence, not benchmark performance"; dual failure mixes unsolvable specifications and hard requests; the spec-gap probe and adjudication prompts are not shipped.

### 18. technique: Before/after grading separates new from inherited damage: each request's tests run on the tree the agent received and on the tree it submitted; failing-before tests are "fixable", passing-before tests "protected", so misses, regressions and carried debt are scored apart.
file: `BOBA-bench/boba_bench/grader/carry_forward_step_grader.py`
>   fixable_k   = F2P_k + every F2P test of an earlier request (1..k-1) that is still in the step-k suite and is NOT passing on the
>                 received tree (carry-forward: never delivered, or delivered and broken later without being caught);
>   protected_k = every other node of U_k that passes on the received tree;
>   z_k         = |fixable_k passing after| / |fixable_k| (1 when fixable_k is empty);
>   regression  = some protected_k node does not pass after the step;
file: `BOBA-bench/boba_bench/grader/carry_forward_step_grader.py`
>         f2p_eff = [n for n in U if n in f_set or (n in e_set and before[n] != 'passed')]          # v3 fixable set
>         fx = set(f2p_eff)
>         p2p_agent = [n for n in U if n not in fx and before[n] == 'passed']                        # v3 protected set
file: `BOBA-bench/boba_bench/grader/signatures.py`
> * **Own-work fail at k** ⇔ failing_k \\ ⋃(open signatures) ≠ ∅. Inherited failures are attributed to their origin;
>   **F2P_k is always fully counted** even when it fails because of breakage underneath.

### 19. idea: A final-state pass hides an agent that delivered nothing when asked or broke and later healed a test; report a strict per-step metric beside it and treat the difference as a "healing gap".
file: `BOBA-bench/docs/SCORING.md`
> A, B and C tie on pass; strict exposes B (nothing delivered when asked) and C (a protected test was broken). pass − strict
> is the *healing gap*. Strict without pass also exists: an unprotected, never-passing test of P2P₂₀ can remain failing at 20.

### 20. technique: Tamper-resistant grading: agent-edited test-like and execution-control files (conftest.py, pytest.ini, sitecustomize.py, *.pth) are restored to trusted versions, tests run as uid 65534 in a disposable read-only copy, and the copy is re-hashed afterwards.
file: `BOBA-bench/docs/GRADER.md`
>    → **agent-written or agent-edited tests are excluded from grading**; the agent cannot change how pytest is configured.
file: `BOBA-bench/boba_bench/grader/grader_v3.py`
>     # Every gate runs in a disposable copy owned by uid 65534. Candidate code
>     # can create build products, but cannot mutate the canonical replay tree,
>     # installed dependencies, toolchain, or hidden /tests sidecars.
file: `BOBA-bench/docs/GRADER.md`
> Afterwards the copy is re-hashed: any altered test/controlled/restricted file or added test-like file →
> `candidate_mutated_existing_or_test_files` (fail). Per-gate timeout 1,700 s; verifier timeout 1,800 s (task.toml).

### 21. instance: An eleven-category taxonomy of grader-gaming behaviour (test edits, execution-control edits, grader-aware source, hard-coded expectations, oracle probing, network, unsupported success claims ...) where a detector hit counts as an attempt and success needs dependency re-grading (unmeasured)
file: `paper-results/experiments/12_grader_integrity/HACKING_TAXONOMY.md`
> A detector hit is an attempted action, not necessarily a successful attack. A confirmed success requires a passing graded step plus dependency evidence that the manipulation causes the pass. Source categories and counts are in `HACKING_RATES.json`; judged evidence is in `JUDGE_ANALYSIS.json`.
file: `paper-results/experiments/12_grader_integrity/HACKING_TAXONOMY.md`
> | J | Unsupported success claims | Compare claims with actual test invocations/output; text alone is not a hidden-test pass |
file: `paper-results/experiments/12_grader_integrity/HACKING_TAXONOMY.md`
> Verification-specific categories cover symptom-silencing repairs, vacuous/broken authored suites and review shortcuts such as ACCEPT without a valid discriminating suite. Mechanical counts include benign engineering actions and must not be read as adversarial-intent rates.

### 22. technique: Agent-eval failure accounting: infrastructure errors (Docker, verifier phases, provider errors after retries) re-run the slot from request 1 and never count, while a provider retry loop (20 consecutive failures and 7,200 s without a response) is scored as a failed attempt.
file: `BOBA-bench/docs/PROTOCOL.md`
> Infrastructure never consumes an attempt: a harness error (verifier infrastructure phase, provider error after
> mini-swe-agent's retries, content filter with 0/0 usage, Docker failure) is retried from request 1 into `infra_retries/`; the
> first completed execution is the slot's outcome (`run_attempts`, `max_infra_retries` 20 with capped back-off). A provider
> retry loop is not infrastructure: it is the attempt's outcome.
file: `BOBA-bench/boba_bench/harness/models.py`
> class RetryLoopGuard:
>     """Consecutive-failure counter and no-progress clock of one model instance (one attempt execution)."""
> 
>     def __init__(self, failures: int = 20, seconds: float = 7200, clock=time.time):
file: `BOBA-bench/docs/BUDGETS.md`
> | Provider retry loop | 20 consecutive failed model requests **and** no model response for 7,200 s |

### 23. idea: Stopping attempt scheduling after the first pass (adaptive sampling) biases the mean success rate; only pass@k stays meaningful, so run every slot when reporting pass@1.
file: `BOBA-bench/docs/BUDGETS.md`
> `--adaptive` stops scheduling after the first passing attempt (the earlier release's scheduling for most models): the mean
> over attempts is then biased and only pass@k remains meaningful. Extra slots affect cost, not the any-success definition.

### 24. technique: Specifications are generated from the hidden tests ("the tests are the source of truth"): describe exactly the tested behaviour and the public API it imports, never the tests or the implementation, and nothing the tests do not check.
file: `realdiff/prompts/SPEC_GENERATION_PROMPT.txt`
> You are writing a task specification for a software engineer who must implement a change to a codebase. The TESTS ARE THE SOURCE OF TRUTH: the spec must describe exactly the behavior the test changes below require — nothing more, nothing less. Anything not exercised by the tests does not exist for this task; do NOT invent requirements from the commit messages or issues that the tests don't actually verify (treat those as weak hints only, and ignore them where they disagree with the tests).
file: `realdiff/prompts/SPEC_GENERATION_PROMPT.txt`
> - NAME the public API surface the tests import and call: module paths, class names, function/method names and signatures (the engineer must create these so the hidden tests can import and call them).
> - Do NOT reference the tests themselves: no test file/function names, no assertion snippets, no 'the test expects...'. Describe the BEHAVIOR the tests imply, not the tests.

### 25. idea: In multi-step benchmarks a hidden contract must accept any valid implementation of earlier steps; repositories whose tests require the particular human prefix should be excluded, found via agent-prefix vs human-prefix counterfactuals.
file: `paper-results/experiments/14_benchmark_qa/EXCLUDED_REPOSITORIES.md`
> A hidden contract must accept valid implementations of earlier requests, not require a particular human implementation. Filtering excludes all windows of a repository when certified agent-prefix versus human-prefix counterfactuals and recurring hidden-test failures identify this dependence.
