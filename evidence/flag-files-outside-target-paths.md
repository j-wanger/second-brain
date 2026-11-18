---
name: Flag changed files outside the declared target paths
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
  - {to: flag-unrequested-changes, as: technique}
---
Before any removal search, flag changed files outside the paths the task declares; this catches leftover scratch scripts and config changes at no test cost.

## Sources
- notes/items/arxiv-org-abs-2607-18161.md: proposed by the note's author, unmeasured; on SWE-Bench, 49.6% of removed lines were scratch reproduction scripts and 35.8% build or config files, while source files lost only 20.4% of their changed lines
- notes/items/arxiv-org-abs-2601-19287.md: the note proposes grading scope discipline by counting diff lines outside the declared file set (inferred, untested)

## History
- 2026-11-16 b13: created from TRIM
- 2026-11-16 b66: Sources line from the MSR review-themes study; also attached to flag-unrequested-changes
- 2026-11-17 b73: Sources line from the CCPM repo study
- 2026-11-17 f-b73: verifier b73 (log 11213): CCPM Sources line removed; the note only proposes an unmeasured scope check, now an Implementations line on flag-unrequested-changes
- 2026-11-18 b139: Sources line from the SWT-Bench repo study
- 2026-11-18 f-b139: verifier b139 (log 19065): SWT-Bench Sources line removed; discarding fixed file classes before grading involves no declared paths and no flagging; now an Implementations line on check-the-scoring-instrument
