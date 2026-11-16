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

## History
- 2026-11-16 b27: created from TestSuiteBench
- 2026-11-16 b34: Sources line from the TestSuiteBench paper
- 2026-11-16 b34: Sources line from the Atlassian flakiness post
