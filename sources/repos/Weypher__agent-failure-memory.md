---
repo: Weypher__agent-failure-memory
url: https://github.com/Weypher/agent-failure-memory
commit: 1827cdb9f8a939d653baf6be3d94f1e00589fe93
studied: 2026-11-16
files_read: [README.md, m1/memory.py, m1/prompts.py, m1/claims.py, m1/accuracy.py, m3/run_m3.py, harness/structured_reflection_provider.py, harness/stage_budget.py, runner/repository_multiturn_structured_r3.py, protocol/protocol.json, protocol/m3-protocol.json, data/results/full/analysis-C.json, data/results/full/analysis-C.log, data/results/m2/analysis-m2.json, data/results/m3/analysis-mini.json, data/results/m3/analysis-gpt54.json]
---
Code and data for an exploratory study of what a repository-repair agent gains on a retry from memory of its own failed attempt (raw history, a model-written lesson, a deterministic signal digest, or both), on 75 BugsInPy bugs, with a replication and a notice-only control.

## Items

### 1. technique: One capped failure record (head+tail, 2000 chars per message, 6000 for final test log) feeds every retry arm: HISTORY shows it verbatim, REFLECT a schema-bound lesson written from it, SIGNAL a deterministic digest
file: `m1/memory.py`
> MESSAGE_CAP = 2000      # per transcript message in the failure record (head 1000 + tail 1000)
> FINAL_LOG_CAP = 6000    # final evaluation output in the failure record (head 3000 + tail 3000)
file: `m1/memory.py`
> Main design (DEV version: git 0e2eb0d). One FAILURE RECORD is built from the failed
> attempt: its transcript and final evaluation output, each message capped by a fixed
> head+tail rule. HISTORY shows that record verbatim; REFLECT shows a model-written lesson
> produced from exactly that record; SIGNAL is a different, deterministic digest (final-evaluation
> facts + the workspace delta, which the record shows only indirectly); BOTH = REFLECT
> + SIGNAL. HISTORY vs REFLECT isolates model processing of identical information.
file: `harness/structured_reflection_provider.py`
>             'required': ['suspected_files', 'suspected_functions', 'root_cause', 'what_failed', 'next_steps'],

### 2. finding: No memory arm beat a plain retry after Holm correction on 181 failures over 52 tasks; differences in resolve rate were 0.094 (HISTORY), 0.072 (REFLECT), 0.055 (SIGNAL), 0.099 (BOTH)
file: `data/results/full/analysis-C.log`
> {"HISTORY-NONE": 0.094, "REFLECT-NONE": 0.072, "SIGNAL-NONE": 0.055, "BOTH-NONE": 0.099}
file: `data/results/full/analysis-C.json`
>   {
>    "contrast": "BOTH-NONE",
>    "task_weighted": 0.11346153846153845,
>    "n_instances": 181,
>    "n_tasks": 52,
>    "difference": 0.09944751381215469,
>    "ci95": [
>     0.015,
>     0.19101123595505617
>    ],
>    "p_permutation": 0.0423957604239576,
>    "p_holm": 0.1695830416958304
>   }
file: `data/results/full/analysis-C.json`
>  "framing": "Estimation: report differences with 95% CIs; a non-significant result is not evidence of no effect.",
file: `protocol/protocol.json`
>  "model": "gpt-5.4-mini-2026-03-17, temperature 1, reasoning low, max 3000 output tokens, conservative byte input bound 96000 for every request.",
limits: one model (gpt-5.4-mini-2026-03-17), temperature 1, no seed; one retry per failure and arm; task-cluster bootstrap, Holm correction; the authors frame it as exploratory and state a non-significant result is not evidence of no effect.

### 3. finding: Model-written lessons named a reference-fix function in 181 failures about twice as often as the failed attempt itself did, yet REFLECT resolved no more than raw HISTORY (CI spans zero)
file: `data/results/full/analysis-C.json`
>   "lesson_function_hit": {
>    "n_instances": 181,
>    "n_tasks": 52,
>    "difference": 0.7016574585635359,
file: `data/results/full/analysis-C.json`
>   "baseline_attempt_function_hit": {
>    "n_instances": 181,
>    "n_tasks": 52,
>    "difference": 0.3756906077348066,
file: `data/results/full/analysis-C.json`
>    "contrast": "REFLECT-HISTORY",
>    "n_instances": 180,
>    "n_tasks": 52,
>    "difference": -0.016666666666666666,
>    "ci95": [
>     -0.08743169398907104,
>     0.04864864864864865
>    ],
file: `m1/accuracy.py`
> Reference locations: changed non-protected .py files, and the functions/methods
> (fixed and buggy versions) whose line spans contain changed lines.
limits: same run as item 2 (gpt-5.4-mini, 181 failures, 52 tasks); hit means the lesson's suspected functions include a reference-fix function, not that the lesson was causally correct.

### 4. finding: A notice-only control (prompt says a previous attempt failed, no content) did not beat a plain retry; HISTORY beat the notice for the mini model (Holm p 0.0326967303269673) but was "not distinguished" for the larger model
file: `data/results/m3/analysis-mini.json`
>    "difference": 0.03225806451612903,
>    "ci95": [
>     -0.049689440993788817,
>     0.11920529801324503
>    ],
>    "p_permutation": 0.5447455254474552,
>    "contrast": "NOTICE-NONE resolved",
>    "p_holm": 0.5447455254474552
>   },
>   {
>    "n_instances": 156,
>    "n_tasks": 46,
>    "difference": 0.12179487179487179,
>    "ci95": [
>     0.04195804195804196,
>     0.2
>    ],
>    "p_permutation": 0.0108989101089891,
>    "contrast": "HISTORY-NOTICE resolved",
>    "p_holm": 0.0326967303269673
file: `data/results/m3/analysis-gpt54.json`
>   "NOTICE-NONE resolved": "not supported",
>   "HISTORY-NOTICE resolved": "not distinguished",
file: `m3/run_m3.py`
> """M3 stage entry: notice-only control (added after an internal pre-submission review). For each existing
file: `data/results/m3/analysis-mini.json`
>  "failures_expected": 181,
>  "failures_analysed": 156,
limits: the mini part is partial (156 of 181 failures analysed, 46 tasks); control added after an internal review, post the main study; one retry per arm; the gpt-5.4 part covers 85 failures.

### 5. finding: In the larger-model replication (85 failures, 32 tasks), raw HISTORY raised the share of retries that edited source over a plain retry (Holm p 0.0327967203279672), but the predeclared H1 was not supported
file: `data/results/m2/analysis-m2.json`
>    "n_instances": 85,
>    "n_tasks": 32,
>    "difference": 0.1411764705882353,
>    "ci95": [
>     0.05128205128205128,
>     0.24096385542168675
>    ],
>    "p_permutation": 0.0163983601639836,
>    "contrast": "HISTORY-NONE edited_any_source",
>    "p_holm": 0.0327967203279672
file: `data/results/m2/analysis-m2.json`
>  "H1_supported": false,
limits: exploratory replication with gpt-5.4-2026-03-05, arms NONE, HISTORY, REFLECT only; H1 not supported under its predeclared rule; one retry per arm.

### 6. technique: Rule-based grounding check on lessons: test names and exception names the lesson mentions must appear in the failure record the model read; counts unsupported claims without judging causal correctness
file: `m1/claims.py`
> A lesson's free text is checked against the failure record the model actually read:
> test-like identifiers (test_*) must name a selected test; exception-like identifiers
> (*Error/*Exception/*Warning) must appear in the record. Counts unsupported claims;
> it does not judge causal correctness (reported as a limitation).
file: `m1/claims.py`
> TEST = re.compile(r'\b(test_\w+)')
> EXC = re.compile(r'\b([A-Z]\w*(?:Error|Exception|Warning))\b')

### 7. technique: Experiment spend is gated by per-stage dollar caps stored in a shared ledger; a changed cap aborts the run unless explicitly amended
file: `harness/stage_budget.py`
>                 if self.db.execute('SELECT cap FROM stage_budget_limits WHERE name=?', (name,)).fetchone()[0] != cap:
>                     raise BudgetStop('Stage cap changed; explicit amendment required')
file: `protocol/m3-protocol.json`
>  "authorization": "REQUIRES explicit user spending authorization before any call (not covered by the M2 authorization); the runner refuses to start unless planning/m3-notice/user-authorization.json records authorized=true, permission M3_NOTICE_ONLY, the parts and these stage caps. Estimated cost about USD47 (mini about USD16, gpt-5.4 about USD31); stage cap USD60 (mini part USD20, gpt54 part USD40); cumulative ledger cap USD220 unchanged (about USD133.7 used before M3).",
