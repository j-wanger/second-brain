---
name: Classify each test attempt and re-prompt with the specific gap
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Target code not yet executed; run every proposed test and sort the outcome as error, no new coverage, or gain. On error send the cleaned error back, on no gain send the still-missing lines, up to 3 attempts per segment.

## Sources
- notes/items/gh-plasma-umass-coverup.md: coverup.py improve_coverage, error_prompt and missing_coverage_prompt

## History
- 2026-11-16 b57: created from CoverUp
- 2026-11-18 b149: Sources line from the CoverUp repo study
- 2026-11-18 f-b149: verifier b149 (log 19915): the b57 CoverUp note already cites coverup.py's improve_coverage loop; the earlier note on the same repository already holds this on the item, so one repository was cited twice; plasma-umass__coverup line removed; statement unchanged
