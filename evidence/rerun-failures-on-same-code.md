---
name: Label a pass and a fail on the same code as flaky
aliases: [same-code rerun, flakiness level tracking]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Rerun only the failing tests on the same code; a pass and a fail there is a flaky result, not a pass. Track each test's flakiness level and look for the change that moved it.

## Sources
- notes/items/testing-googleblog-com-2016-05-flaky-tests-at-google-and-how-we-html.md: presubmit reruns failing tests; flakiness levels tracked; auto-quarantine could mask a race
- notes/items/docs-github-com-en-actions-how-tos-manage-workflow-runs-re-run-workflows-and-job.md: re-runs keep the commit: fail then pass is a flake; proposed: one identical retry per graded run (unmeasured)
- notes/items/mill-build-org-blog-4-flaky-tests-html.md: Dropbox: a flake passed after reruns, committed code only; tests needing two reruns quarantined
- notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md: reruns only failing paths; whole-task reruns: weaker
- notes/items/arxiv-org-abs-2602-05465.md: FlakeBench labels flaky one pass and one fail at one revision
- notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md: up to 5 reruns, one build
- notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md: same-commit rerun separates flakes; record each file's fail-then-pass per commit (inferred)
- notes/items/arxiv-org-abs-2602-02307.md: fail and pass across one run's attempts; cancellations excluded
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: --measure-flakiness prints "failed k out of N+1"
- notes/items/research-google-pubs-speculative-testing-at-google-with-transition-prediction.md: verified culprits come from a rerun verifier; culprits blamed by few targets are dropped as noise
- notes/items/engineering-atspotify-com-2019-11-test-flakiness-methods-for-identifying-and-dea.md: Spotify: per-commit failure records are fast but test a moving target; a flake passes and fails on the same code
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: one pass after a fail at the same commit proves nondeterminism; ten reruns only prove a consistent break (the note's argument against Athena's ten retries)
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md: count flakes only from same-commit reruns, since real regressions and their fixes also flip across commits
- notes/items/engineering-fb-com-2020-12-10-developer-tools-probabilistic-flakiness.md: Meta trusts a pass and retries a failure on the same code, with configs and service versions pinned; fail then pass is flaky, an all-fail group is real
- notes/items/gh-yongjip-mergetrain.md: the note's rule: rerun a red CI job once on the same SHA; if it passes, record a flake on that test and do not send the change back (proposed)
- notes/items/engineering-fb-com-2020-12-10-developer-tools-probabilistic-flakiness.md: bound: a pass is near-truth only for a test on fixed code; a passing agent run is one draw (the note's limit)

## History
- 2026-11-16 b6: created from Google's flaky tests post
- 2026-11-16 b7: Sources line from the GitHub re-run docs; statement unchanged
- 2026-11-16 b7: Sources line from Li Haoyi's flaky tests post; statement unchanged
- 2026-11-16 b9: Sources line from the Treeherder Confirm Failure note; statement unchanged
- 2026-11-16 b12: Sources line added from the LLM flaky-test classification study
- 2026-11-16 b20: Sources line from the Chromium execution-failure flakiness paper; GitHub and Firefox lines tightened to fit the body cap, content unchanged
- 2026-11-16 f-b24: Sources line from Test Impact Analysis, moved out of the failure-history-mostly-flakes statement (verifier b24, log 3050); four Sources lines reworded for room, content kept; statement unchanged
- 2026-11-16 b32: Sources line added, from Flaky Builds in GitHub Actions
- 2026-11-16 f-b28: Sources line from Node's test runner, merged from flakiness-as-k-of-n (verifier b28, log 3638); Google, GitHub, Firefox and Test Impact Analysis glosses shortened for room; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 f-b32: Firefox Sources line gets back 'whole-task reruns: weaker' (verifier b32, log 4307: adding a Sources line dropped another source's claim; the GitHub line's '(unmeasured)' is present); Test Impact Analysis, Chromium and GitHub lines reworded shorter, content kept; statement unchanged
- 2026-11-16 b40: Sources line from Google's speculative testing paper
- 2026-11-16 f-b35: Sources line from Spotify's flaky-test post restored (verifier b35, log 4813: logged by b35 but absent from the file); Sources lines past the sixth are not counted against the cap; statement unchanged
- 2026-11-16 b44: Sources line added from Dropbox's Athena post
- 2026-11-16 b51: Sources line from Apple's flaky-test ranking paper; statement unchanged
- 2026-11-17 b71: Sources line from Meta's flakiness post
- 2026-11-17 b71: Sources line from mergetrain
- 2026-11-17 f-b71: verifier b71 (missed item): a bound line from Meta's post, the limit its note states on trusting a pass; statement unchanged
