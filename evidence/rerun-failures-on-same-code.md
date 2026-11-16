---
name: Label a pass and a fail on the same code as flaky
aliases: [same-code rerun, flakiness level tracking]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Rerun only the failing tests on the same code; a pass and a fail there is a flaky result, not a pass. Track each test's flakiness level and look for the change that moved it.

## Sources
- notes/items/testing-googleblog-com-2016-05-flaky-tests-at-google-and-how-we-html.md: presubmit reruns failing tests; flakiness levels tracked; auto-quarantine "could easily mask a real race condition"
- notes/items/docs-github-com-en-actions-how-tos-manage-workflow-runs-re-run-workflows-and-job.md: re-runs keep the commit, so fail then pass is a flake; one identical-input retry per graded run proposed
- notes/items/mill-build-org-blog-4-flaky-tests-html.md: Dropbox counted a flake as a pass after reruns, on committed code only; tests needing two reruns were quarantined
- notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md: Firefox reruns only failing paths
- notes/items/arxiv-org-abs-2602-05465.md: FlakeBench labels flaky one pass and one fail at one revision
- notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md: up to 5 reruns, one build
- notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md: a same-commit rerun separates flakes; record each file's fail-then-pass at one commit (inferred)
- notes/items/arxiv-org-abs-2602-02307.md: fails and passes across attempts of one run; cancellations excluded
- notes/items/testing-googleblog-com-2016-05-flaky-tests-at-google-and-how-we-html.md: presubmit reruns failing tests; a tool tracks flakiness levels; auto-quarantine could mask a race
- notes/items/docs-github-com-en-actions-how-tos-manage-workflow-runs-re-run-workflows-and-job.md: re-runs keep the commit, so fail then pass is a flake; proposed: one identical retry per graded run (unmeasured)
- notes/items/mill-build-org-blog-4-flaky-tests-html.md: Dropbox counted a flake as a pass after reruns, on committed code only; tests needing two reruns were quarantined
- notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md: reruns only failing paths
- notes/items/arxiv-org-abs-2602-05465.md: FlakeBench labels flaky one pass and one fail at one revision
- notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md: up to 5 reruns, one build
- notes/items/martinfowler-com-articles-rise-test-impact-analysis-html.md: same-commit rerun separates flakes; record each file's fail-then-pass at one commit (inferred)
- notes/items/gh-nodejs-node-blob-main-test-common-index-js.md: --measure-flakiness prints "failed k out of N+1"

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
