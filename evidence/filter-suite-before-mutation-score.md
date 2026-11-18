---
name: Drop reference-failing and flaky tests before computing mutation score
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Before computing mutation score, exclude generated tests that fail on the reference, run the suite 3 times on the reference, and drop tests whose outcome changes.

## Sources
- notes/items/gh-eth-sri-testsuitebench.md: paper section 3 scoring
- notes/items/arxiv-org-abs-2610-13065.md: section 2.6; the second reference trial runs at a quarter of the CPU quota to widen race windows; reference-failing tests never count as kills
- notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md: the note applies it to generated tests: disqualify one that flips when rerun against a correct implementation, or sign-test discordance may be noise
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: the note's inference: run each generated test a few times against correct implementations and drop tests that flip before scoring
- notes/items/arxiv-org-abs-2610-15964.md: TeSearch scores mutation on passing tests only, since a failing test kills every mutant
- notes/items/gh-leaplabthu-absolute-zero-reasoner.md: the AZR note: a test giving different results across two runs against the same correct implementation scores zero
- sources/repos/ccsnow127__TeSearch.md: repo measure.py scores mutation on the green subset, re-probes coverage on it, and drops the suite if that subset fails a rerun
- sources/repos/eth-sri__testsuitebench.md: test_suite_eval.py counts a mutant killed only by a test that passed every reference trial; the second trial gets a quarter of the CPU quota so racing tests show as flaky

## History
- 2026-11-16 b27: created from TestSuiteBench
- 2026-11-16 b34: Sources line from the TestSuiteBench paper
- 2026-11-16 b34: Sources line from the Atlassian flakiness post
- 2026-11-16 b40: Sources line from Slack's flaky-test post
- 2026-11-16 b44: Sources line added from Dropbox's Athena post
- 2026-11-16 f-b40: Sources line from slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression removed (verifier b40, log 5761): Slack does no mutation scoring; the plan is held as an applies line
- 2026-11-16 b56: Sources line from TeSearch; statement unchanged
- 2026-11-17 b70: Sources line added, from Absolute Zero Reasoner
- 2026-11-17 b118: Sources line from the TeSearch repo; statement unchanged
- 2026-11-17 b124: Sources line from the TestSuiteBench repo study; statement unchanged
