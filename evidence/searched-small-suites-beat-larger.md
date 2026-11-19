---
name: Archive-searched test suites were stronger and smaller than baselines
kind: finding
attached_to:
  - {to: size-niches-in-archive, as: evidence+}
---
On 129 TestGenEval Python modules, archive-searched suites reached quality 0.91 to 0.98 at 29 to 39 tests; the best model baseline reached 0.83 to 0.90 at 52 to 67 tests, and plain Claude Code 0.891 at 51.6.

## Sources
- notes/items/arxiv-org-abs-2610-15964.md: section 5; quality is coverage times mutation score; 50 calls, three models

## History
- 2026-11-16 b56: created from TeSearch
- 2026-11-19 f-owner: detached from search-from-an-archive (owner ruling 2026-11-19: evidence+ there needs a comparison that removes or varies the archive; it compares the searched suites with model baselines, with no archive ablation; it bears on the size-niche archive technique that produced the small strong suites); attached to size-niches-in-archive as evidence+
