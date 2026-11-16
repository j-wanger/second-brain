---
name: The scoring code is part of the measurement; check it
aliases: [instrument errors, harness audit, silent grader bugs]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: grader-surfaces-uncertainty, type: overlaps, why: "shared: a broken setup must fail loudly, not fall back; differs: this covers counting, cost and record-keeping code, not one verdict"}
  - {to: preregister-runs-keep-failures, type: supports, why: "an ungraded run silently stored as a failure is a dropped outcome by another route"}
---
The code that grades, logs, replays and costs a run can fail silently yet print a plausible number. Check it with invariants before trusting scores: the graded fraction, a replay that reproduces recorded results, and who wrote each record.

## Implementations
- notes/items/arxiv-org-abs-2611-04399.md: Silent Instrument Errors finds in HAL and tau2-bench archives ungraded runs scored as failures, doubled cost, grader actions in agent records and a name check falling to a default path
- notes/items/gh-gradle-test-retry-gradle-plugin.md: grade each test-designer suite on correct implementations; if most fail there, blame the harness (inferred)
- notes/items/agents-md.md: one tool silently drops instruction files past a combined 32 KiB cap, so an arm's context can vanish (documented)
- notes/items/arxiv-org-abs-2601-13295.md: CooperBench's grader later dropped a union-merge fallback, so published numbers and the current grader differ (from code comments)
- notes/items/gh-carlrannaberg-claudekit.md: parallel stop hooks rewrite one stats file and lose counts (inferred from code)
- notes/items/arxiv-org-abs-2508-13144.md: the released quick-start computes signal and noise differently from the paper (avoid)
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2's grading image runs its install step as `( cmd ) || true`, which hides install failures (the case to avoid)
- notes/items/arxiv-org-abs-2603-11337.md: RewardHackingAgents' logger misses child-process reads and a fallback injects a perfect-score patch, maybe part of its 50% tamper rate (code read; the case to avoid)
- +14 more like these: notes/items/arxiv-org-abs-2412-02883.md (text-parsed grading); notes/items/arxiv-org-abs-2410-00752.md (failed runs dropped; avoid); notes/items/arxiv-org-abs-2507-02825.md; notes/items/gh-facebookresearch-swe-sweep.md; notes/items/arxiv-org-abs-2610-31972.md (replay drift); notes/items/arxiv-org-abs-2611-02676.md; notes/items/ddkang-substack-com-p-swe-bench-verified-is-flawed-despite.md (parser as oracle); notes/items/gh-int128-parallel-test-action.md (drops nested suites); notes/items/gh-langfuse-langfuse.md; notes/items/gh-metr-task-standard.md; notes/items/gh-microsoft-skillopt.md (wording bonus; avoid); notes/items/gh-cooperbench-cooperbench.md (unmeasured); notes/items/gh-evalplus-evalplus.md; notes/items/gh-facebookresearch-testgeneval.md (avoid)

## History
- 2026-11-16 b4: created from Silent Instrument Errors Reorder Agent Leaderboards; partial overlap with grader-surfaces-uncertainty
- 2026-11-16 b7: regrade-flip-count attached (Li Haoyi's flaky tests post); statement unchanged
- 2026-11-16 b9: refined with the Gradle test-retry plugin; statement unchanged
- 2026-11-16 b9: cost-per-correct-result (technique) attached from SWE-Bench+; statement unchanged
- 2026-11-16 b9: published-scores-above-reruns (evidence+) attached from AI Agents That Matter; statement unchanged
- 2026-11-16 b10: technique attached from the mutation-testing-elements schema; statement unchanged
- 2026-11-16 b10: exit-cuts-piped-output (evidence+) and two techniques attached from the Node process I/O docs; statement unchanged
- 2026-11-16 b10: repeat-and-shuffle-suite (technique) attached from Test Desiderata; statement unchanged
- 2026-11-16 b10: refined with the AGENTS.md format note; statement unchanged
- 2026-11-16 f-b9: cost-per-correct-result detached (verifier b9: a cost denominator is a metric design choice, covered by cost-beside-accuracy); statement unchanged
- 2026-11-16 b11: positive-control-vs-random (technique) attached from Repairs for Whom; statement unchanged
- 2026-11-16 b11: vanished-method-overcounts-deletion attached from Understanding Test Deletion; statement unchanged
- 2026-11-16 b11: done-signal-never-read (evidence+) and audit-loop-exits-from-ledger (technique) attached from Tokenomics; statement unchanged
- 2026-11-16 b11: pin-metric-tool-version (technique) attached from Measuring Code Sloppiness; statement unchanged
- 2026-11-16 b11: two-metric-definitions-neither-reproduced (evidence+) and net-change-from-two-tree-counts (technique) attached from the scc study; statement unchanged
- 2026-11-16 b12: hand-audit-automatic-matcher (technique) attached; statement unchanged
- 2026-11-16 b12: judge-missed-most-human-flags (evidence+) attached from DriftBench; statement unchanged
- 2026-11-16 f-b11: two-metric-definitions-neither-reproduced dropped as project content and pin-one-metric-definition (technique) attached in its place (verifier b11); statement unchanged
- 2026-11-16 b13: refined with CooperBench; released-items-ungradeable and standing-gradeability-sweep attached; store-trial-count-per-cell attached from tau-bench; statement unchanged
- 2026-11-16 b13: early-stop-metric-credits-useless-critic (evidence+) attached; statement unchanged
- 2026-11-16 b13: confirmed-hack-rule (technique) attached; statement unchanged
- 2026-11-16 b14: refined with claudekit; statement unchanged
- 2026-11-16 b14: reward-counts-word-in-stdout (evidence+) attached from R2E-Gym; statement unchanged
- 2026-11-16 b14: byte-savings-not-dollar-savings (evidence+) attached from rtk; statement unchanged
- 2026-11-16 b15: one-mutant-killed-needs-failing-count (technique) attached from smixs/code-quality; statement unchanged
- 2026-11-16 b15: pin-metric-tool-version gained a Sources line from the SlopCodeBench repo study; statement unchanged
- 2026-11-16 b15: orchestration-realm-blocks-nondeterminism (technique) attached from tintinweb/pi-subagents; statement unchanged
- 2026-11-16 b15: reference-solution-run gained a Sources line from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 b16: benchmark-graders-faulty (evidence+) attached from Large Language Monkeys; statement unchanged
- 2026-11-16 b16: freeze-dependencies-after-first-install (technique) attached from SWE-rebench; statement unchanged
- 2026-11-16 b16: log-parser-errors-hid-wrong-patches (evidence+) attached from UTBoost; statement unchanged
- 2026-11-16 b16: refined with Signal and Noise; statement unchanged
- 2026-11-16 b16: cost-instrument-errors (evidence+) attached from SWE-Effi; statement unchanged
- 2026-11-16 b16: env-barriers-in-failures (evidence+) attached from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 b17: refined with SWE-rebench V2; statement unchanged
- 2026-11-16 b18: integrity-check-from-sealed-bundle and model-check-reward-lifecycle (technique) attached from BenchShield; statement unchanged
- 2026-11-16 b18: polarity-and-determinism-gate (technique) and cache-convention-double-counted-cost (evidence+) attached from Harness or Model?; statement unchanged
- 2026-11-16 b18: regenerate-numbers-and-byte-compare (technique) attached from What Does a Harness Buy?; statement unchanged
- 2026-11-16 b18: regrade-matched-archive and checksum-caught-replay-mismatch (evidence+) attached from Re-executing Coding-Agent Evaluations; statement unchanged
- 2026-11-16 b18: oracle-mutated-state-graded-reference and invariants-and-controls-disjoint (evidence+), oracle-invariants (technique) attached from When Agent Evaluation Becomes Unreliable; statement unchanged
- 2026-11-16 f-b17: refined with RewardHackingAgents, replacing the dropped finding hack-bench-code-cannot-back-numbers (verifier b17: code read, not run, is an unmeasured observation); statement unchanged
- 2026-11-16 f-b17: other Implementations glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 b19: refined with the reproducible offline eval paper (counted line; two glosses shortened for room, content kept); staged-tool-state-replay and generated-task-solvable-gate attached; statement unchanged
- 2026-11-16 b19: refined with the judge input-assurance paper (counted line); renderer-dropped-tool-calls and render-structured-only-message attached; statement unchanged
- 2026-11-16 f-b18: integrity-check-from-sealed-bundle (technique) merged into regrade-from-recorded-artifacts (verifier b18: near-duplicate node); statement unchanged
- 2026-11-16 b20: judge-excused-retry-loops (evidence+) and delete-and-resume-shift-test (technique) attached from the token-waste paper; statement unchanged
- 2026-11-16 b20: refined with the UTBoost post; Sources line on log-parser-errors-hid-wrong-patches; statement unchanged
- 2026-11-16 b20: answer-key-errors-cap-the-score (evidence+) and report-score-ceiling (technique) attached from the LoCoMo audit post; statement unchanged
- 2026-11-16 b20: benchmark-validity-rubric, sequential-defect-sample and null-and-tamper-agent-floor (technique) attached, Sources line on pin-metric-tool-version, from Epoch AI's SWE-bench Verified review; statement unchanged
- 2026-11-16 b20: event-stream-omits-system-prompt (evidence+) attached from UNCUT; statement unchanged
- 2026-11-16 b21: exit-zero-hides-provider-failure and flag-tokens-at-zero-cost (technique) attached from LiteLLM; statement unchanged
- 2026-11-16 b21: write-every-output-even-empty (technique) attached from skeptic; statement unchanged
- 2026-11-16 b21: in-run-retry-flake-definition-misses and history-filters-dropped-runs (evidence+) attached from ctrf github-test-reporter; statement unchanged
- 2026-11-16 b21: refined with parallel-test-action (counted line); statement unchanged
- 2026-11-16 b22: seed-each-resample-from-run-seed (technique) and stats-code-misnames-its-test (evidence+) attached from deep-significance; statement unchanged
- 2026-11-16 b22: refined with Langfuse (counted line); statement unchanged
- 2026-11-16 b22: refined with the METR Task Standard (counted line); statement unchanged
- 2026-11-16 b22: refined with SkillOpt (counted line); statement unchanged
- 2026-11-16 b22: Sources line on polarity-and-determinism-gate from lgtm-agent-eval-harness; statement unchanged
- 2026-11-16 b22: first-match-regex-misclassified-failure (evidence+) attached from Node.js reliability reports; statement unchanged
- 2026-11-16 f-b21: SWE-sweep base-test rule added to the counted line, moved from drop-tasks-unstable-over-reruns (verifier b21: same topic, not that technique); statement unchanged
- 2026-11-16 b23: agent-rpc-over-pipes (technique) attached from pipod; statement unchanged
- 2026-11-16 b23: bootstrap-rank-stability-biased (evidence+) attached from agentstats; statement unchanged
- 2026-11-16 b23: capture-diff-in-finally (technique) attached from SWE-bench Pro; statement unchanged
- 2026-11-16 b23: closed-exit-status-set (technique) attached from mini-swe-agent; statement unchanged
- 2026-11-16 b23: refuse-pass-without-run-evidence (technique) and zero-tests-scored-resolved (evidence+) attached from the SWE-bench harness; statement unchanged
- 2026-11-16 f-b22: SkillOpt counted-line entry marked avoid (verifier b22, log 2760: a wording bonus is the case to avoid); statement unchanged
- 2026-11-16 b24: backend-conformance-suite (technique) attached from Inspect AI; statement unchanged
- 2026-11-16 b24: child-trace-left-out-of-count (evidence+) attached from the fresh-flags audit; statement unchanged
- 2026-11-16 b24: declared-field-ignored-by-scorer (evidence+) attached from Red-Teaming the Grader; statement unchanged
- 2026-11-16 b25: refined twice with TestGenEval (one counted line; five glosses shortened for room); mutation-cap-adds-uncertainty (evidence+) attached and a Sources line on state-the-score-rule; statement unchanged
- 2026-11-16 b25: refined with TDD-Bench Verified (counted line; two glosses shortened for room); Sources line on reference-solution-run; statement unchanged
- 2026-11-16 b26: refined with the ABC checklist paper; statement unchanged; five findings attached
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 11 lines counted; glosses shortened, no source dropped
- 2026-11-16 b27: harness-defect-and-raw-test-gate (evidence+) and known-green-known-red-harness-check (technique) attached from the independent verifier study; statement unchanged
- 2026-11-16 b27: offline-validation-on-fresh-trees (technique) and gold-failed-own-quality-gate (evidence+) attached from SessionFarmer; statement unchanged
- 2026-11-16 b27: mutant-timeout-from-baseline (technique) attached from the Trail of Bits mutation testing post; statement unchanged
- 2026-11-16 b27: refined with the CooperBench repo; statement unchanged
- 2026-11-16 b27: core-numbers-took-five-reruns (evidence+) attached from the CooperBench repo; statement unchanged
- 2026-11-16 b27: broken-scorer-negative-control, green-baseline-before-mutating and grader-invocation-witness (technique) attached from evalmut; statement unchanged
- 2026-11-16 b27: refined with EvalPlus (counted line; one gloss shortened for room); statement unchanged
- 2026-11-16 b27: drop-items-reference-tests-miss (technique) attached from the TestGenEval repo; statement unchanged
- 2026-11-16 b27: refined with the TestGenEval repo (counted line, the case to avoid; one gloss shortened for room); statement unchanged
