---
repo: harbor-framework__harbor
lens: measure
docs_read: [adapters/autocodebench/README.md, adapters/bird_bench/README.md, adapters/clbench/README.md, adapters/cooperbench/README.md, adapters/deveval/README.md, adapters/humanevalfix/README.md, adapters/medagentbench/README.md, adapters/ml_dev_bench/README.md, adapters/scienceagentbench/README.md, adapters/swebench_multilingual/README.md, adapters/swebench/README.md, adapters/swebenchpro/README.md, adapters/swtbench/README.md]
---
## Items

### finding: ScienceAgentBench parity: unpatched original harness scored 21.77 +/- 2.45% vs Harbor; after fixing an output-path prompt bug and missing dependencies, original 33.72 +/- 0.91% vs Harbor 31.76 +/- 1.18% (Claude Code, claude-haiku-4-5)
file: `adapters/scienceagentbench/README.md`
> | claude-code@2.1.63 | claude-haiku-4-5-20251001 | Success Rate | 5 | 102 | 33.72 +/- 0.91% | 31.76 +/- 1.18% |
file: `adapters/scienceagentbench/README.md`
> Initial unpatched SAB Modal runs scored `21.77 +/- 2.45%` (mean ± SEM) across `[31.37, 19.61, 20.59, 17.65, 19.61]` and exposed two recurring parity confounds: the Modal inference prompt instructed the agent to write to `/testbed/pred_results/{output_fname}` even though `output_fname` already included `pred_results/...`, and the SAB base image lacked several benchmark-wide dependencies that repeatedly appeared in Harbor-favored tasks.
limits: 5 runs, 102 tasks, claude-code@2.1.63 with claude-haiku-4-5-20251001; the "original" side is a patched SAB harness, not the upstream one; 2 tasks (sab_72, sab_102) stated as non-deterministic.

### finding: SWE-bench Verified full run: official leaderboard mini-swe-agent with gpt-5-mini resolved 0.563 vs Harbor 0.545 ± 0.007 over 3 reruns on 499 comparable tasks
file: `adapters/swebench/README.md`
> | `mini-swe-agent==2.1.0` | `openai/gpt-5-mini` | Resolved Rate | 3 | `499 comparable tasks (~100% of full set)` | `0.563 ± 0.000` | `0.545 ± 0.007` |
> Across the three Harbor runs, the resolved rates were `0.531`, `0.551`, and `0.553` on the `499` comparable tasks.
limits: official side is a single fixed Docent export (SEM shown as 0.000); one task (scikit-learn__scikit-learn-14710) excluded as a recurring Daytona timeout; Docent collection name says mini-v2.0.0 but metadata reports 2.1.0. Earlier Terminal-Bench-chain results (e.g. terminus-2 with Sonnet 4.5, 70.0 TB vs 68.6 Harbor, runs N/A) are kept in the README as historical.

### finding: SWE-bench Multilingual parity on 50 language-stratified tasks with Codex gpt-5-mini: original 0.333 ± 0.007 vs Harbor 0.333 ± 0.033, per-run Harbor 40.0%, 30.0%, 30.0%
file: `adapters/swebench_multilingual/README.md`
> | codex@0.117.0 | gpt-5-mini | Resolved Rate | 3 | 50 tasks (16.7% of full set) | 0.333 ± 0.007 | 0.333 ± 0.033 |
> - Original benchmark run resolved rates: `32.0%, 34.0%, 34.0%`
> - Harbor adapter run resolved rates: `40.0%, 30.0%, 30.0%`
limits: 3 runs, 50-task fixed subset, codex@0.117.0 with GPT-5 mini on Daytona; supersedes an earlier single-run parity result; "Results vary between runs due to LLM sampling randomness".

### finding: SWE-bench Pro parity with Codex: gpt-5-mini 35.7 ± 0.6 original vs 36.3 ± 1.0 Harbor on 100 tasks; gpt-5.4 65.0 ± 6.5 vs 62.5 ± 2.5 on 10 tasks after an adapter patch
file: `adapters/swebenchpro/README.md`
> | codex@0.77.0 | gpt-5-mini-2025-08-07 | Resolved Rate (%) | 6 | 100 tasks (14% of full set) | 35.7 ± 0.6 | 36.3 ± 1.0 |
> | codex@0.114.0 | gpt-5.4 | Resolved Rate (%) | 4 | 10 tasks (1.4% of full set) | 65.0 ± 6.5 | 62.5 ± 2.5 |
limits: 6 runs on a random 100-task sample (cost-saving), then 4 runs on 10 tasks after patching the adapter; 15/731 tasks have invalid gold patches and 9/731 time out.

### finding: SWT-Bench eval-only parity: Claude Code, Terminus-2 and OpenHands with claude-haiku-4-5 scored identically on original vs adapter evaluation (20.55, 22.63, 20.32) on 433 tasks
file: `adapters/swtbench/README.md`
> | claude-code | claude-haiku-4-5-20251001 | Resolved Rate (%) | N/A              | 433 tasks (100% of verified set) | 20.55                          | 20.55                  |
> | terminus-2  | claude-haiku-4-5-20251001 | Resolved Rate (%) | N/A              | 433 tasks (100% of verified set) | 22.63                          | 22.63                  |
> | openhands   | claude-haiku-4-5-20251001 | Resolved Rate (%) | N/A              | 433 tasks (100% of verified set) | 20.32                          | 20.32                  |
> - We only compared the eval parity instead of harness parity. This is because the original benchmark does not provide an inference script. To evaluate agent performance on the original SWT-Bench benchmark, we extract the `diff` information from `panes/post-test.txt` and convert it into a prediction JSON file. This file follows the format required by [SWT-Bench](https://github.com/logic-star-ai/swt-bench) for evaluation.
limits: number of runs N/A; same agent outputs regraded by both evaluators, so this checks grading, not the agent harness; compared against the Terminal-Bench adapter column; oracle expected 97.7%, not 100%.

### finding: DevEval parity chain: original vs Terminal-Bench adapter 22.8% vs 21.6% (claude-code, claude-4-opus) and 22.4% vs 23.6% (codex, o4-mini); TB vs Harbor 40.7% vs 38.1% (claude-4-5-haiku) on 63 tasks
file: `adapters/deveval/README.md`
> | claude-code | claude-4-opus | Accuracy | 5 | 63 tasks (100% of full set) | 22.8% ± 4.3% | 21.6% ± 3.3% |
> | codex | o4-mini | Accuracy | 5 | 63 tasks (100% of full set) | 22.4% ± 4.4% | 23.6% ± 2.3% |
file: `adapters/deveval/README.md`
> | claude-code | claude-4-5-haiku | Accuracy | 3 | 63 tasks (100% of full set) | 40.7% ± 2.8% | 38.1% ± 2.4% |
file: `adapters/deveval/README.md`
> 2. **Non-determinism**: Model temperature and sampling introduce 3-4% variance across runs
limits: 5 trials (step 1) and 3 trials (step 2); parity is transitive through the Terminal-Bench adapter, not a direct original-vs-Harbor run; TextCNN excluded; authors state 3-4% run-to-run variance.

### finding: AutoCodeBench Lite200 parity chain with OpenHands: original 32.2% vs TB adapter 31.2% (DeepSeek-V3.1); TB 55.5% vs Harbor 55.5% (deepseek-v3.2)
file: `adapters/autocodebench/README.md`
> | OpenHands | DeepSeek-V3.1 | Pass Rate | 3                | 200 tasks (100% of Lite200 set) | 32.2% ± 2.1%                   | 31.2% ± 1.5%           |
file: `adapters/autocodebench/README.md`
> | OpenHands | deepseek-v3.2 | Pass Rate | 3                | 200 tasks (100% of Lite200 set) | 55.5% ± 1.3%           | 55.5% ± 1.5%               |
limits: 3 runs per side; the two steps use different model versions and the chain is transitive; Lite200 is a subset of "consistently solvable tasks" out of 3,920.

### finding: HumanEvalFix parity, OpenHands original vs Harbor on 164 tasks: gpt-4o-mini 55.28% ± 2.47% vs 56.10% ± 0.93%; gpt-5-mini 98.2% ± 0.6% vs 98.0% ± 0.4%
file: `adapters/humanevalfix/README.md`
> | openhands | gpt-4o-mini | Accuracy | 3 | 164 tasks (100% of full set) | 55.28% ± 2.47% | 56.10% ± 0.93% |
> | openhands | gpt-5-mini | Accuracy | 3 | 164 tasks (100% of full set) | 98.2% ± 0.6% | 98.0% ± 0.4% |
> Note: All experiments conducted on Daytona with `OPENHANDS_MAX_ITERATIONS=10` and `OPENHANDS_ENABLE_PROMPT_EXTENSIONS=false`. Original OpenHands uses sequential execution; Harbor uses n=4 concurrent trials.
limits: 3 trials; instructions use an OpenHands-specific prompt format; Python subset only; sequential (original) vs 4 concurrent (Harbor) execution.

### finding: CL-bench parity on a fixed 50-task subset with Codex gpt-5.2 and a gpt-4o-mini judge: original 12.00% ± 1.15% vs Harbor 10.67% ± 1.33%, run ranges 10–14% vs 8–12%
file: `adapters/clbench/README.md`
> Scores are reported as `mean ± sample SEM`, following the Harbor adapter reporting format. Run ranges overlap (`original: 10–14%`, `Harbor: 8–12%`), satisfying the Harbor parity range-overlap criterion.
file: `adapters/clbench/README.md`
> | codex@0.118.0 | gpt-5.2 | gpt-4o-mini | Solving Rate | 3 | 12.00% ± 1.15% | 10.67% ± 1.33% |
file: `adapters/clbench/README.md`
> **Note**: High run-to-run variance is expected given the small sample size (50 tasks), all-or-nothing rubric scoring, and LLM judge non-determinism.
limits: 3 runs, 50 tasks selected before scoring; LLM judge non-deterministic even at temperature 0; Harbor runs had 2 and 4 exceptions in runs 1 and 3.

### finding: CooperBench two-agent parity on the 50-task flash subset with openhands-sdk and gemini-3-flash-preview: official harness 32.7% +/- 1.3% vs Harbor 30.7% +/- 1.3%
file: `adapters/cooperbench/README.md`
> | openhands-sdk@1.10.0 | gemini-3-flash-preview | pass_rate | 3 | 50 | 32.7% +/- 1.3% | 30.7% +/- 1.3% |
limits: 3 runs on Modal; standard single-agent CLI agents cannot be used for parity because the two-agent architecture runs in sidecars; Redis messages are unauthenticated, as in the original.

### finding: BIRD text-to-SQL parity on a 150-task stratified subset with codex gpt-5-mini: original 58.67 ± 0.38 vs Harbor 58.23% ± 0.23% execution accuracy
file: `adapters/bird_bench/README.md`
> | codex@0.77.0 | gpt-5-mini | EX (%) | 3                | 150 tasks (9.8% of full dev set) | 58.67 ± 0.38                   | 58.23% ± 0.23%             |
limits: 3 runs; 150 tasks (seed 42) chosen for cost; Harbor verifier was aligned to official evaluation.py to avoid score drift; instructions adapted for CLI agents.

### finding: ml-dev-bench parity with openhands@1.4.0 and gpt-5-mini on 33 tasks: original 63.64 +/- 1.75 vs Harbor 61.62 +/- 1.01 task success rate
file: `adapters/ml_dev_bench/README.md`
> | `openhands@1.4.0` | `gpt-5-mini` | Task success rate | 3 | 33 | `63.64 +/- 1.75` | `61.62 +/- 1.01` |
limits: 3 runs, 33 tasks; only 26 of 33 tasks have oracle solutions.

### finding: MedAgentBench parity with HTTPAgent gpt-4o-mini on 300 tasks: original 58.00% ± 0.88% vs Harbor 57.89% ± 0.29% success rate
file: `adapters/medagentbench/README.md`
> | HTTPAgent | gpt-4o-mini | Success Rate | 3 | 300 tasks | 58.00% ± 0.88% | 57.89% ± 0.29% |
limits: 3 trials; Harbor side uses a custom parity agent mirroring official GET/POST/FINISH semantics; "API-model runs are still non-deterministic across trials even at low temperature".
