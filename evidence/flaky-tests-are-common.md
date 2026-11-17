---
name: Test results flake often enough to dominate failures
aliases: [flaky tests at scale]
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
In one large CI system about 1.5% of test runs were flaky (pass and fail on the same code), almost 16% of tests flaked at some point, and about 84% of pass-to-fail transitions involved a flaky test.

## Sources
- notes/items/testing-googleblog-com-2016-05-flaky-tests-at-google-and-how-we-html.md: Google 2016; a 2017 follow-up found large tests 14% flaky against 0.5% for small; Gao et al. found platform, start state and timing changed coverage by up to 184 lines
- notes/items/doi-org-10-1109-icse-seip-2017-16.md: Leong et al. 2019, read with the TAP paper: 84% of Google's transitions came from flaky tests, and selection by transition history did worse than expected
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: the blog cites the same Google figures: 1.5% of runs, 16% of tests, 84% of post-submit pass-to-fail transitions

## History
- 2026-11-16 b6: created from Google's flaky tests post
- 2026-11-16 b35: Sources line added from the TAP paper
- 2026-11-16 b64: Sources line from Danjou's CI-for-agents post
