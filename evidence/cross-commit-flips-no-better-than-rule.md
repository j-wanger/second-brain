---
name: Flip rate across commits barely beat a simple flake rule
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
On 200 labelled industrial tests, flip rate across changing commits scored F1 62.5% unweighted and 68.8% with the best decay; a plain "never five failures in a row" rule scored 67.3%. The threshold moved 21% between folds.

## Sources
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md: Gruber et al.'s follow-up, as summarised by the note; flips across commits also include real regressions and their fixes

## History
- 2026-11-16 b15: created from Apple's flaky-test ranking paper
