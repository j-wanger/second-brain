---
name: Fit a diff to the judge by ranking whole hunks
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Trim the diff a judge sees to a character budget (12000) by keeping whole hunks, non-test files first, then by lines changed plus three times a count of logic markers such as if, return, error and timeout.

## Sources
- sources/repos/FoundryHQ-AI__swe-prbench.md: judge.py _build_structured_diff_snippet; unmeasured

## History
- 2026-11-17 b94: created from the SWE-PRBench repo note
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): budgets the diff part of one judge prompt
