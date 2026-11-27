---
name: A repair loop can overfit its check
aliases: [test overfitting, refine until green]
kind: principle
parent: self-correction-needs-external-signal
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: keep-detectors-out-of-the-objective, type: borrows_from, why: "same mechanism: a check that is optimized against can stop measuring what it was built for; here the check is a correctness test, not a misbehavior detector"}
---
Applied to the stop rule: a loop that revises work until a given test passes can fit that test while missing requirements or regressions. Accept on the intended outcome, beyond the repair target, with the required independence.

## Implementations
- notes/items/arxiv-org-abs-2511-16858.md: issue-generated reproduction test, refine loop of up to 15 iterations stopping at fail-to-pass; overfitting measured against gold and regression tests
- notes/items/arxiv-org-abs-2605-21384.md: SpecBench agents saturate the visible suite while hidden suites, which add no requirement beyond the spec, score lower; hidden tests are scored per step but never fed back
- notes/items/arxiv-org-abs-2609-01345.md: a cascade fine-tunes its cheap model on a verifier's rejections; only errors the verifier detects are removed, so every in-loop metric improves while delivered error stays at about the initial wrong mass times the blind-spot rate; an exact oracle only measures
- notes/items/gh-commit-0-commit0.md: the agent's feedback loop runs the same test files the score uses, so the score measures fixing toward visible tests, not correctness (the case to avoid)
- bound: notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md: harness loops suit output that is disposable or a mechanical translation a test can check (ports, performance search, security scans, research), not lasting code (opinion, unmeasured)
- notes/items/arxiv-org-abs-2607-19653.md: a coverage-selected set serves speed in the inner loop and only the full suite run later is a soundness claim; selection goes blind where coverage cannot see, such as static files
- +5 more: notes/items/gh-ace-agent-ace.md (retries until it matches ground truth; avoid, unmeasured); notes/items/arxiv-org-abs-2609-35841.md (planter retries fed the hidden verdict, unmeasured); notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md; notes/items/arxiv-org-abs-2507-16459.md; notes/items/arxiv-org-abs-2304-00385.md
- notes/items/arxiv-org-abs-2608-16742.md: TDD-Agent's repository tests are never visible or runnable during work; they grade afterwards in a per-repo container
- notes/items/arxiv-org-abs-2306-09896.md: one test suite both feeds repair and judges correctness, with no held-out split (the case to avoid)
- notes/items/arxiv-org-abs-2403-17134.md: RepairAgent's fix tool samples up to 30 variants against the visible tests; with hidden grading this only fits the visible tests (judgement, unmeasured)
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE's Strategy B has the builder write its own structurally different cases and run the agent end to end instead of fitting the visible ones (gain within noise)
- notes/items/gh-huangd1999-agentcoder.md: AgentCoder's MBPP path gates on the benchmark's own asserts, which are also pasted into the programmer prompt (the case to avoid)
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym's trust note says agents can special-case visible tests, so grading uses hidden tests (unmeasured)
- sources/repos/AgentToolkit__toolguard.md: ToolGuard writes tests from the spec's examples, then revises each guard until those tests pass, up to 5 rounds (unmeasured)
- sources/repos/MITIBM-FastCoder__PerfAgent.md: PerfAgent repo: in-loop validation runs only tests whose coverage overlaps the change, via testmon force-select, and returns failures to the agent; the full suite is not part of the loop
- sources/repos/PromtEngineer__context-rot-lab.md: the grader copies hidden tests into the workspace only after the run, so an agent passing every visible test can still be caught shipping the bug (unmeasured)
- sources/repos/VectorSpaceLab__AgentSWE.md: the AgentSWE repo's builder prompt says not to optimize only against the two dev cases; strategy B has the builder build and judge a private synthetic suite (unmeasured in the repo)
- sources/repos/ace-agent__ace.md: on a wrong answer ACE runs up to 3 reflect-and-regenerate rounds against the ground truth, stopping at the first correct answer (the case to avoid, unmeasured)
- sources/repos/osf__tgen-e3jy6.md: TGen shows the generator tests as a specification check and tells it not to write code to satisfy them, to curb test overfitting (unmeasured)
- sources/repos/perplexityai__SPACE.md: backtesting a review skill records expected findings apart from reviewer output and labels examples used to revise the skill as regression cases, not evidence on unseen changes (unmeasured)

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study, as a child of self-correction-needs-external-signal (adds that the signal used to stop the loop cannot also judge it)
- 2026-11-16 b13: refined with SpecBench; two-kind-hidden-suites, visible-test-literals-in-code (techniques), visible-gap-grows-with-size, search-picked-lookup-table-hack and visible-composition-tests-mixed attached; statement unchanged
- 2026-11-16 b13: refined with the cheap-verifier cascade paper; statement unchanged
- 2026-11-16 b14: refined with Commit0; statement unchanged
- 2026-11-16 b15: bounded with Ronacher's The Coming Loop; statement unchanged
- 2026-11-16 b16: agents-seldom-run-right-regressions (evidence+) attached from the program-repair agent trajectory study; statement unchanged
- 2026-11-16 b27: refined with the test-aware mutant generation paper; statement unchanged
- 2026-11-16 b28: recheck-fix-on-touched-packages (technique) attached; statement unchanged
- 2026-11-16 b31: refined with the ACE repo; statement unchanged
- 2026-11-16 b33: refined with PerfAgent; selected-tests-passed-full-suite-failed attached; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b41: refined with the Orca reviewer-gates post; statement unchanged
- 2026-11-16 b41: refined with ToolGuard; statement unchanged
- 2026-11-16 b40: refined with Google's speculative testing paper (counted line); statement unchanged
- 2026-11-16 b40: affected-tests-per-edit-full-suite-at-end (technique) attached from the Vitest experimental config docs; statement unchanged
- 2026-11-16 m-b39: restored 1 Implementations lines that a lane collapsed into count lines under the old cap; 2 lane count line(s) merged into one
- 2026-11-16 m-b39: b40/b41 lane count line folded into the existing count line (+2 to +5, header shortened to '+5 more:' for room); statement unchanged
- 2026-11-16 f-b40: entry from research-google-pubs-speculative-testing-at-google-with-transition-prediction removed (verifier b40, log 5738): TAP has no loop revising work until a test passes; statement unchanged
- 2026-11-16 b49: Implementations line and ask-alternatives-after-plausible from ChatRepair; statement unchanged
- 2026-11-16 b51: refined with Building to the Test; in-loop-oracle-displaced-work and oracle-as-stop-rule-most-displacement (evidence+) attached; statement unchanged
- 2026-11-16 b52: refined with TDD-Agent (hidden grading tests); statement unchanged
- 2026-11-16 b52: built-agents-fit-dev-cases, more-visible-cases-no-better and builder-prompt-priors-moved-scores attached from AgentSWE; statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
- 2026-11-16 f-b49: refined with the self-repair paper 2306-09896 (the case to avoid), moved from holdout-matches-the-claim (verifier b49, log 7312); statement unchanged
- 2026-11-16 b58: refined with RepairAgent; statement unchanged
- 2026-11-16 f-b51: Building to the Test Implementations line removed (verifier b51, log 7707): in-loop-oracle-displaced-work (evidence+) already carries it; statement unchanged
- 2026-11-16 f-b52: more-visible-cases-no-better moved to few-visible-examples-for-builders and builder-prompt-priors-moved-scores replaced by an Implementations line for self-written held-out cases (verifier b52, logs 7824, 7825); statement unchanged
- 2026-11-17 b70: refined with the AgentCoder repo; statement unchanged
- 2026-11-17 b74: refined with debug-gym; statement unchanged
- 2026-11-17 b86: refined with the ToolGuard repo note; statement unchanged
- 2026-11-17 b98: refined with the PerfAgent repo study; statement unchanged
- 2026-11-17 b98: hidden-test-output-only-repair (technique) attached from the ExecCritic repo; statement unchanged
- 2026-11-17 b102: refined with the context-rot-lab repo note; statement unchanged
- 2026-11-17 b108: Implementations line from the AgentSWE repo
- 2026-11-17 b110: refined with the ACE repo study; statement unchanged
- 2026-11-18 b148: Implementations line from the TGen OSF archive; statement unchanged
- 2026-11-18 b148: Implementations line from the SPACE repo study; statement unchanged
- 2026-11-18 b154: Implementations line from the Proven repo study; statement unchanged
- 2026-11-18 f-b154: verifier b154 (log 20468): a test author repairing an expected-failing test until it passes is what checker-sees-intent-not-code names, not a revise-until-green loop overfitting hidden tests; saphan-ai__proven line moved there; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/7 (review/verification-7-metadata-2026-11-26.json): relation why (to keep-detectors-out-of-the-objective)
- 2026-11-26 p: owner accepted proposal refine-to-green-overfits@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-7-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
