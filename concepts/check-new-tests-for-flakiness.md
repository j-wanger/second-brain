---
name: Check a new test for flakiness before it counts
aliases: [flake check at admission, born-flaky tests]
kind: process
parent: measure-checker-on-a-panel
io: {input: a newly added or changed test, operation: "run it several times, under load, before it joins the suite", output: "the test admitted, or sent back as flaky"}
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: time-bound-measures-the-platform, type: supports, why: "timing bounds and async waits are the leading cause of flaky tests"}
status: dropped
demoted_to: check-new-tests-for-flakiness
---
Applied to admitting a new test: run it several times, under load, before it counts as a check. Most flaky tests are flaky from the commit that adds them, so one green run lets them in.

## Implementations
- notes/items/doi-org-10-1145-3476105.md: if most flaky files were flaky from the change that added them, a stop check can run only new or changed test files a few times under load (the note's inference)
- notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md: run each agent-written suite k times against correct implementations; a disagreement marks the test flaky, and a mutant only it kills does not count (inferred)
- bound: notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md: running each changed test 50-100 times is too slow without unlimited servers (the slides' judgement)
- notes/items/arxiv-org-abs-2207-01047.md: async wait being a top cause, a test-designer agent's tests may flake; run each generated test at least twice on a correct implementation, and count a split result as a defect (inferred)
- notes/items/slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression.md: counting tests with no history as flaky let broken new tests reach main; a new test needs reruns (the case to avoid)
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: new tests are stress-run before they can block others; flakiness can come from production code, not only the test (third-party summary of a talk, unverified)
- notes/items/gh-kubernetes-community-blob-main-contributors-devel-sig-testing-flaky-tests-md.md: before a generated test counts a planted bug as caught, run it several times against correct implementations with a timeout; a flip marks a flake, not a catch (the note's proposal, untested)
- notes/items/gh-python-cpython-pull-108896.md: run each generated test twice before grading; a flip marks it flaky (proposed)
- notes/items/arxiv-org-abs-2601-08998.md: a nondeterministic generated test graded against implementations looks like a false failure or a lucky catch; rerun and drop mixed-result tests before scoring (inferred)
- notes/items/arxiv-org-abs-2610-15964.md: before mutants run, the passing subset runs once more; if it fails, the suite is dropped as flaky
- notes/items/gh-qodo-ai-qodo-cover.md: Qodo Cover can rerun a passing generated test to reject flaky ones, but the rerun count defaults to 1, so one green run admits it (the case to avoid)
- notes/items/engineering-fb-com-2020-12-10-developer-tools-probabilistic-flakiness.md: one run against a correct implementation catches a test with pf = 0.05 only 5% of the time; k runs catch it with 1-(0.95)^k (arithmetic, unmeasured)
- notes/items/arxiv-org-abs-2402-09745.md: a test counts as flaky if it fails in any of k reruns; rerunning a false-failure check k times separates a wrong test from a nondeterministic one (the note's proposal)
- sources/repos/RyanAlberts__best-of-Agent-Harnesses.md: mining eval tasks from a repository's history keeps a commit only if its hidden tests fail at the parent and pass with the commit twice, since a changing result is flaky (unmeasured)
- sources/repos/google-gemini__gemini-cli.md: an eval is promoted to the PR-gating suite only after passing 3/3 on every model over the last 7 nightly runs; a fix passing 2/3 may be inherent noise (unmeasured)

## History
- 2026-11-16 b35: created from the flaky-test survey; no idea covered checking a test for flakiness when it is added; child of measure-checker-on-a-panel (adds: the checker's own nondeterminism, checked at admission)
- 2026-11-16 b35: refined and bounded with Spotify's flaky-test post; statement unchanged
- 2026-11-16 b41: refined with the JavaScript flaky-test study; statement unchanged
- 2026-11-16 b40: refined with Slack's flaky-test post; statement unchanged
- 2026-11-16 b44: refined with Dropbox's Athena post; statement unchanged
- 2026-11-16 b46: refined with Kubernetes' flaky-test policy; statement unchanged
- 2026-11-16 b47: refined with the CPython --fail-rerun pull request; statement unchanged
- 2026-11-16 b55: refined, Implementations line from the DBMS flakiness note
- 2026-11-16 b56: refined with TeSearch; statement unchanged
- 2026-11-16 b63: new-test-flake-check-guard-on-mass-new (technique) and admission-check-misses-outside-flakes (evidence-) attached from Datadog's Early Flake Detection docs; statement unchanged (it claims most, not all)
- 2026-11-16 b67: refined with Qodo Cover; statement unchanged
- 2026-11-17 b71: refined with Meta's flakiness post; statement unchanged
- 2026-11-17 b78: refined with WEFix; statement unchanged
- 2026-11-17 b103: refined with the best-of-Agent-Harnesses repo study; statement unchanged
- 2026-11-17 b129: refined with the Gemini CLI repo study; statement unchanged
- 2026-11-18 c: demoted to technique check-new-tests-for-flakiness on flaky-results-mislead-agents: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
