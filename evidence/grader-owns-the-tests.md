---
name: Grade against the grader's own copy of the tests
aliases: [reset tests at grading, read-only tests]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Before scoring, restore the original tests so edits by the agent do not count. Read-only tests block edits but not special-casing inputs or overloading comparisons; hidden tests cut cheating near zero but lowered real performance.

## Sources
- notes/items/arxiv-org-abs-2510-20270.md: ImpossibleBench reset_tests re-applies the test patch; Figure 7 compares hidden, read-only and writable tests
- notes/items/arxiv-org-abs-2609-09133.md, notes/items/gh-msr-orchard-execcritic.md: ExecCritic (paper, code) freezes the test bundle across rounds; builder sees failure output capped at 6,000 characters
- notes/items/arxiv-org-abs-2503-11926.md: cheating: code passes, but fails once agent test edits are reverted; a lower bound
- notes/items/aider-chat-docs-usage-lint-test-html.md: run checks from main's copy, which a builder cannot weaken (inferred)
- notes/items/arxiv-org-abs-2601-13295.md: CooperBench strips agent test-file edits before grading
- notes/items/arxiv-org-abs-2610-22791.md: grading scripts re-copied before each gate
- notes/items/gh-scaleapi-swe-bench-pro-os.md: restores tests, fixtures, mocks and snapshots
- notes/items/arxiv-org-abs-2512-18552.md: oracle tests restored from a tag
- notes/items/arxiv-org-abs-2607-27250.md: restores tests to base, runs only the gold test patch
- notes/items/arxiv-org-abs-2603-03823.md: SWE-CI rdd mode strips tests from the programmer's container and restores the grader's copy; in default tdd mode integrity rests on a prompt line (the case to avoid)
- notes/items/gh-safety-research-impossiblebench.md: ImpossibleBench repo, read-only tests stop test edits but not special-casing
- notes/items/gh-safety-research-impossiblebench.md: ImpossibleBench repo, hidden tests drop cheating near zero but hurt honest pass rate
- notes/items/gh-safety-research-impossiblebench.md: get_eval_script checks test files back out from the base commit after the run
- notes/items/gh-skylenage-ai-swe-ci.md: SWE-CI repo, rdd mode deletes tests/ from the programmer's container and restores it afterwards
- notes/items/gh-pooriaarab-benchmark-test-weakening.md: the candidate must pass a hidden copy of the original tests, so edits to the visible tests cannot hide the bug
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: the evaluator strips hunks that modify test files from the agent's patch unless a flag allows them
- sources/repos/SKYLENAGE-AI__SWE-CI.md: rdd mode removes the tests folder from the programmer's container, so the requirement document must not mention tests
- sources/repos/WenJing95__stale-docs-data.md: the original test files and pytest.ini are put back and a held-out feature test added before scoring
- sources/repos/amazon-agi__BOBA-bench.md: agent-edited test-like and execution-control files (conftest.py, pytest.ini, sitecustomize.py, *.pth) are restored; gates run as uid 65534 in a disposable copy, re-hashed afterwards
- sources/repos/scaleapi__SWE-bench_Pro-os.md: repo study, V2 test.sh resets every test-code path to HEAD, deletes untracked test files and reverts agent edits under fixtures, mocks and snapshots; unmeasured
- sources/repos/scaleapi__SWE-Atlas.md: SWE Atlas rf test.sh strips the agent's edits to known test files for the test-pass reward only; rubrics are graded on the full diff, since some languages keep tests inline in source modules (unmeasured)

## History
- 2026-11-16 b4: created from ImpossibleBench
- 2026-11-16 b4: Sources line from ExecCritic; statement unchanged
- 2026-11-16 b5: Sources line from agent-rules-bench; statement unchanged
- 2026-11-16 f5: agent-rules-bench Sources line removed (verifier b5: a clean checkout without the arm's docs is not restoring the original tests); moved to independent-verifier
- 2026-11-16 b9: Sources line from the CoT monitoring paper; statement unchanged
- 2026-11-16 b12: Sources line from aider's lint and test loop
- 2026-11-16 b13: Sources line from the SWE-bench test-overfitting study; statement unchanged
- 2026-11-16 b13: Sources line from CooperBench; statement unchanged
- 2026-11-16 b14: ExecCritic repo added to the ExecCritic paper's Sources line (body at cap); statement unchanged
- 2026-11-16 f-b13: SWE-bench test-overfitting Sources line removed (verifier b13: the study neither restores nor strips tests before scoring; the read-only rule is the note author's advice)
- 2026-11-16 b16: Sources line from the reward-hacking generalization paper; statement unchanged
- 2026-11-16 f-b16: reward-hacking misalignment study Sources line removed (verifier b16: the note only advises making a tester's tests read-only; it neither restores nor strips tests before scoring)
- 2026-11-16 b18: Sources line from Self-HPO; statement unchanged
- 2026-11-16 b23: Sources line from SWE-bench Pro; ExecCritic and aider glosses shortened for room; statement unchanged
- 2026-11-16 b26: Sources line from Self-Play SWE-RL; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 0 lines counted; one Sources line shortened, content kept
- 2026-11-16 b30: Sources line from the two-agent context-file ablation; two glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 f-b26: verifier b26 (log 3281): the ExecCritic clause on capped failure output, cut unlogged in b26, restored; ImpossibleBench and CoT-monitoring lines reworded for room, content kept; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b50: Sources line from SWE-CI; statement unchanged
- 2026-11-16 b53: Sources line from the ImpossibleBench repo (read-only)
- 2026-11-16 b53: Sources line from the ImpossibleBench repo (hidden)
- 2026-11-16 b53: Sources line from the ImpossibleBench repo (reset)
- 2026-11-16 b53: Sources line from the SWE-CI repo
- 2026-11-16 b67: Sources line from benchmark-test-weakening; statement unchanged
- 2026-11-17 b91: Sources line added, from the SWE-Gate repository
- 2026-11-17 b104: Sources line from the SWE-CI repo study
- 2026-11-17 b108: Sources line from the stale-docs data repo
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
- 2026-11-17 b120: Sources line from the CooperBench repo study; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16797): CooperBench repo Sources line removed; notes/items/arxiv-org-abs-2601-13295.md already records that CooperBench strips agent test files before grading
- 2026-11-18 b153: Sources line from the second ImpossibleBench repo study; statement unchanged
- 2026-11-18 b154: Sources line from the SWE-bench Pro repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20426): a second study of one repository is not a second source (verifier precedent, f-b144); the three access levels and the base-commit checkout are already cited; safety-research__impossiblebench line removed; statement unchanged
- 2026-11-18 f-b154: Sources line from the SWE Atlas repo study, from the dropped rival strip-test-edits-for-test-reward-only (verifier b154, log 20475); statement unchanged
