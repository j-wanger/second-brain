---
name: Label a pass and a fail on the same code as flaky
aliases: [same-code rerun, flakiness level tracking]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Rerun only the failing tests on the same code; a pass and a fail there is a flaky result, not a pass. Track each test's flakiness level and look for the change that moved it.

## Sources
- notes/items/testing-googleblog-com-2016-05-flaky-tests-at-google-and-how-we-html.md: Google presubmit reruns failing tests; a second tool watches flakiness levels; auto-quarantine of flaky tests "could easily mask a real race condition"
- notes/items/docs-github-com-en-actions-how-tos-manage-workflow-runs-re-run-workflows-and-job.md: GitHub re-runs keep the original commit; a file that fails in attempt N's record and passes in attempt N+1's is a flake, with no judge needed; proposed for graded agent runs as retry once at identical input, a pass-after-fail counted as a flaky cell (unmeasured)
- notes/items/mill-build-org-blog-4-flaky-tests-html.md: Dropbox counted a flaky run only as a passed test with reruns on committed code, never on proposed changes; only tests that needed two reruns went to quarantine
- notes/items/firefox-source-docs-mozilla-org-testing-treeherder-try-index-html.md: Firefox reruns only failing test paths, calling whole-task reruns weaker

## History
- 2026-11-16 b6: created from Google's flaky tests post
- 2026-11-16 b7: Sources line from the GitHub re-run docs; statement unchanged
- 2026-11-16 b7: Sources line from Li Haoyi's flaky tests post; statement unchanged
- 2026-11-16 b9: Sources line from the Treeherder Confirm Failure note; statement unchanged
