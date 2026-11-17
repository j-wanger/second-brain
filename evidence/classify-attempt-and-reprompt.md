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
