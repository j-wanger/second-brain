---
name: Measure a checker on right and wrong candidates, not one reference
aliases: [test suite validity, over-specified tests, valid-alternative panel]
kind: principle
parent: independent-verifier
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: obligations-before-prohibitions, type: overlaps, why: "shared: a one-sided check has a trivial pass; differs: here the checker itself is scored on both sides"}
---
Applied to a test suite or other checker: passing one reference and failing the unfixed state overrates it. Score it on hidden valid alternatives it must accept and wrong candidates it must reject, or over-specified and under-checking tests pass.

## Implementations
- notes/items/arxiv-org-abs-2610-12289.md: TestPrism scores each generated suite on a hidden per-task panel: initial state, reference, four valid alternatives, five invalid agent candidates
- notes/items/gh-controllablemodel-swe-skills-bench.md: hidden tests are generated from the same requirement document the agent sees, so they may reward following the document over correctness (unmeasured)
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench grades a test written from requirements by whether it kills every mutant the developer's test kills, not by whether it runs
- notes/items/arxiv-org-abs-2410-06992.md: SWE-Bench+: a pass can come from leaked answers or tests too weak to separate right and wrong patches
- notes/items/arxiv-org-abs-2410-06992.md: run the grading tests against planted mutants of the reference first; survivors show weak tests and cap what the score means (proposed, unmeasured)
- notes/items/latent-space-reading-end-swe-bench-verified.md: run each grading test against two or more independent correct implementations; a test failing any of them is narrow and is dropped or fixed (proposed, unmeasured)
- +26 more like these: notes/items/arxiv-org-abs-2503-15223.md (divergence is not wrongness); notes/items/arxiv-org-abs-2410-00752.md (mutation harder to game); notes/items/arxiv-org-abs-2402-09171.md (coverage a proxy); notes/items/aclanthology-org-2026-findings-acl-1976.md (suite failing the fix still kills; avoid); notes/items/arxiv-org-abs-2608-15188.md; notes/items/arxiv-org-abs-2604-01518.md; notes/items/arxiv-org-abs-2603-27745.md; notes/items/arxiv-org-abs-2506-03136.md; notes/items/arxiv-org-abs-2610-14460.md; notes/items/arxiv-org-abs-2609-01345.md; notes/items/arxiv-org-abs-2603-00520.md; notes/items/arxiv-org-abs-2502-01619.md; notes/items/doi-org-10-1145-3213846-3213875.md (real later failures); notes/items/doi-org-10-1145-2568225-2568271.md (kills judge); notes/items/latent-space-reading-end-swe-bench-verified.md (unstated-detail saturation); notes/items/gh-openclaw-openclaw-tree-main-agents-skills-test-audit.md (restated implementation); notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md (reruns on correct code); notes/items/arxiv-org-abs-2412-14137.md; notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md; notes/items/testdesiderata-com.md; notes/items/arxiv-org-abs-2406-09843.md; notes/items/arxiv-org-abs-2610-10619.md; notes/items/arxiv-org-abs-2610-33708.md; notes/items/blog-trailofbits-com-2026-04-01-mutation-testing-for-the-agentic-era.md; notes/items/gh-egnaro9-evalmut.md; notes/items/gh-evalplus-evalplus.md

## History
- 2026-11-16 b7: created from TestPrism as a child of independent-verifier (adds the false-reject side of measuring a checker); joint-success-on-panel, reference-only-test-score-overstates and test-suite-failure-mix attached
- 2026-11-16 b8: refined with SWE-Skills-Bench; statement unchanged
- 2026-11-16 b8: refined with the test-audit skill; statement unchanged
- 2026-11-16 b9: refined with the Treeherder Confirm Failure note; statement unchanged
- 2026-11-16 b9: refined with Req2Test-Bench; statement unchanged; pass-rate-overstates-test-adequacy and hidden-code-moves-pass-not-adequacy attached
- 2026-11-16 b9: refined with SWE-Bench+; statement unchanged; swe-bench-passes-leak-or-weak, filtered-resolution-halves and post-cutoff-passes-mostly-wrong attached
- 2026-11-16 b9: refined with the SWE-bench Verified retirement writeup; statement unchanged; openclaw and Treeherder lines folded into the count; narrow-and-wide-tests and audit-reliably-failed-tasks attached
- 2026-11-16 b10: technique attached from the mutation-testing-elements schema; statement unchanged
- 2026-11-16 b10: recurring-class-scan-replayed (evidence+) attached from the Node batch-file spawning docs; statement unchanged
- 2026-11-16 b10: passing-llm-assertions-weak-kill, judge-direction-bias (evidence+) and two-by-two-checker-grid (technique) attached from the LLM-generated oracles paper; statement unchanged
- 2026-11-16 b10: refined with the test-generator design-choices preprint; four-cell-test-outcomes (technique) attached; statement unchanged
- 2026-11-16 b10: refined with OpenAI's SWE-bench post (counted line); second-implementation-differs-on-purpose (technique) attached; statement unchanged
- 2026-11-16 b10: refined with Test Desiderata (counted line); specificity-from-kill-matrix (technique) attached; statement unchanged
- 2026-11-16 b11: refined with the coverage-effectiveness study; coverage-weak-once-size-fixed, mutation-score-also-size-confounded (evidence+ and evidence-), two techniques attached; statement unchanged
- 2026-11-16 b11: refined with the test-suite reduction study; reduced-suites-miss-real-failures (evidence+ and evidence-), replay-on-past-failures-predicts-best, failed-build-detection-loss attached; statement unchanged
- 2026-11-16 b13: refined with UTGen/UTDebug (counted line); failing-prompt-lowers-output-accuracy and model-tests-rarely-failing-and-correct attached; statement unchanged
- 2026-11-16 b13: overfit-patches-less-covered (evidence+) attached; statement unchanged
- 2026-11-16 b13: refined with SWE-ABS (counted line); strengthened-tests-reject-passing-patches, generated-tests-reject-valid-fixes, kill-surviving-wrong-mutants and decouple-tests-from-reference attached; statement unchanged
- 2026-11-16 b13: torture-suite-pass-still-gapped (evidence+) attached from SpecBench; statement unchanged
- 2026-11-16 b13: diff-coverage (technique) and changed-lines-mostly-unrun (evidence+) attached from the agentic PR coverage study; statement unchanged
- 2026-11-16 b13: three-trial-test-admission (technique) attached from LoopsBench; statement unchanged
- 2026-11-16 b13: refined with the cheap-verifier cascade paper (counted line); stronger-verifier-over-rejects attached; statement unchanged
- 2026-11-16 b14: score-test-on-patch-panel (technique) attached from the ExecCritic repo; statement unchanged
- 2026-11-16 b14: execution-validated-task (technique) attached from R2E-Gym; statement unchanged
- 2026-11-16 f-b13: verifier b13: restored the unmeasured marker on the latent-space tail entry, dropped when b13 refines rewrote the counted tail; UTGen kept as a counted entry; statement unchanged
- 2026-11-16 b15: footprint-misreads-crafted-edits (evidence+) attached from Parsimony; statement unchanged
- 2026-11-16 f-b14: execution-validated-task detached (verifier b14: its one-old/one-new filter is the single-reference check this idea says overrates a checker); moved to independent-verifier; statement unchanged
- 2026-11-16 b16: refined with the LLM-versus-rule mutation study (counted line); statement unchanged
- 2026-11-16 b16: flag-tests-failing-on-guessed-names (technique) attached from SWE-rebench; statement unchanged
- 2026-11-16 b16: more-hidden-tests-fewer-spurious-passes and reproducers-trigger-bug-half-the-time (evidence+) attached from the program-repair agent trajectory study; statement unchanged
- 2026-11-16 b16: augmented-tests-expose-passing-patches (evidence+) and differential-oracle-against-reference (technique) attached from UTBoost; statement unchanged
- 2026-11-16 b18: narrow-tests-most-task-fixes (evidence+) attached from SWE-Bench Pro Verified; statement unchanged
- 2026-11-16 b18: refined with Re-executing Coding-Agent Evaluations; statement unchanged
- 2026-11-16 b18: known-answer-controls-for-oracle (technique) and invariants-and-controls-disjoint (evidence+) attached from When Agent Evaluation Becomes Unreliable; statement unchanged
- 2026-11-16 b20: Sources lines on augmented-tests-expose-passing-patches and differential-oracle-against-reference from the UTBoost post; statement unchanged
- 2026-11-16 b20: generous-judge-passed-vague-answers (evidence+) and known-wrong-answers-calibrate-judge (technique) attached from the LoCoMo audit post; statement unchanged
- 2026-11-16 b20: Sources line on narrow-and-wide-tests from Epoch AI's SWE-bench Verified review; statement unchanged
- 2026-11-16 b20: labelled-decision-replay (technique) and Sources line on three-trial-test-admission from ECC; statement unchanged
- 2026-11-16 b21: withheld-hunk-flags-mostly-false (evidence-) and nop-oracle-controls-found-nothing (evidence+) attached from skeptic; statement unchanged
- 2026-11-16 b22: topic-word-scanner-false-alarms (evidence+) attached from Inspect Scout; statement unchanged
- 2026-11-16 b22: monitor-release-gate (technique) attached from METR inspect-agents; statement unchanged
- 2026-11-16 b22: one-mistake-wrong-solutions (technique) attached from lgtm-agent-eval-harness; statement unchanged
- 2026-11-16 b23: isolation-probe-controls (technique) attached from SPACE; statement unchanged
- 2026-11-16 b23: blind-reimplementation-check (technique) attached from SWE-bench Pro; statement unchanged
- 2026-11-16 b24: scope-mutants-to-pure-logic (technique) attached from coop; statement unchanged
- 2026-11-16 b24: reference-ladder-ordering (technique) attached from hone; statement unchanged
- 2026-11-16 b24: mutated-references-exposed-false-passes (evidence+) attached from Red-Teaming the Grader; statement unchanged
- 2026-11-16 b25: audit-tasks-by-defect-class, agents-flag-humans-confirm-task-audit and repair-tasks-instructions-first (technique) attached and a Sources line on narrow-tests-most-task-fixes, all from OpenAI's SWE-bench Pro audit note; statement unchanged
- 2026-11-16 b25: refined with SWE-Mutation (counted line, the case to avoid; three glosses shortened for room); locate-mutations-on-fix-trace, mutant-strategy-groups and deterministic-mutant-acceptance (technique) attached; statement unchanged
- 2026-11-16 b25: refined with TestGen-LLM (counted line; three glosses shortened for room); statement unchanged
- 2026-11-16 b25: six-run-baseline-subtraction and no-new-fail-to-fail (technique) attached from SWT-Bench; statement unchanged
- 2026-11-16 b25: refined with TestGenEval (counted line; three glosses shortened for room); report-unfiltered-pass (technique) and generated-suites-weak-on-real-code (evidence+) attached; statement unchanged
- 2026-11-16 b25: discrimination-gates-coverage-score and run-only-agent-added-tests (technique), coverage-blind-to-correctness (evidence+) attached from TDD-Bench Verified; statement unchanged
- 2026-11-16 b25: fault-first-test-generation (technique) and unique-kills-add-no-coverage (evidence+) attached from ACH; statement unchanged
- 2026-11-16 b25: refined twice with the PatchDiff study (one counted line; four glosses shortened for room); full-suite-fails-plausible-patches, plausible-patches-diverge, flagged-patches-mostly-uncertain and divergence-types (evidence+), diff-references-for-spec-gaps (technique) attached and a Sources line on differential-oracle-against-reference; statement unchanged
- 2026-11-16 b25: passing-rewrites-as-valid-alternatives (technique) attached from SWE-smith; statement unchanged
- 2026-11-16 b26: refined with CURE; statement unchanged; score-each-test-by-split, suite-discrimination-condition (technique) and pass-correct-only-reward-lets-wrong-pass (evidence+) attached
- 2026-11-16 b26: refined with NITR; statement unchanged
- 2026-11-16 b26: refined with PROBE; statement unchanged; two findings and two techniques attached
- 2026-11-16 b26: refined with the Claude-authored tests study; statement unchanged; low-kill-tests-held-the-defects and two techniques attached
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 21 lines counted; glosses shortened, no source dropped
- 2026-11-16 b27: generated-tests-trigger-not-detect (evidence+), criteria-barely-beat-random-on-llm-bugs (evidence-) and split-misses-by-trigger-and-detect (technique) attached from the traditional test criteria study; statement unchanged
- 2026-11-16 b27: undetected-mutants-mostly-real (evidence+) attached from the test-aware mutant generation paper; statement unchanged
- 2026-11-16 b27: witness-fails-with-expected-signature (technique) attached from WitnessGym; statement unchanged
- 2026-11-16 b27: refined with TestJack (counted line; one gloss shortened for room); statement unchanged
- 2026-11-16 b27: refute-pass-with-witness-test (technique) and witness-audit-refuted-a-third-of-passes (evidence+) attached from TestJack; statement unchanged
- 2026-11-16 b27: harness-defect-and-raw-test-gate (evidence+) attached from the independent verifier study; statement unchanged
- 2026-11-16 b27: refined with Veritas; statement unchanged
- 2026-11-16 b27: force-each-branch-outcome (technique), covered-outcomes-flip-unnoticed, detection-diverges-from-slicing (evidence+) and survivors-split-input-and-assertion (evidence+ and evidence-) attached from Veritas; statement unchanged
- 2026-11-16 b27: first-suites-missed-clause-mutants, solver-refinement-trades-error-types (evidence+) and suite-gate-gold-base-bound-mutants (technique) attached from SessionFarmer; statement unchanged
- 2026-11-16 b27: refined with the Trail of Bits mutation testing post; statement unchanged
- 2026-11-16 b27: spec-audit-changed-a-sixth-of-features (evidence+) attached from the CooperBench repo; statement unchanged
- 2026-11-16 b27: refined with evalmut (counted line); grader-mutation-outcome-classes (technique) and ported-assertions-half-blind (evidence+) attached; statement unchanged
- 2026-11-16 b27: agents-build-what-they-cannot-test, reference-executable-raised-validity-only, weak-suites-small-and-shape-only (evidence+) and filter-suite-before-mutation-score (technique) attached from TestSuiteBench; statement unchanged
- 2026-11-16 b27: refined with EvalPlus; statement unchanged
- 2026-11-16 b27: contract-filter-on-generated-inputs and set-cover-suite-reduction (technique) attached from EvalPlus; statement unchanged
