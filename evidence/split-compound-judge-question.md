---
name: Splitting a compound judge question removed a false positive
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence+}
---
One compound judge question scored 0.79 on a "how would you fix it?" message; split into two predicates combined in code, they scored 0.29 and 0.38 on it and 0.95 on messages where yes was right.

## Sources
- sources/repos/qybaihe__mu.md: docs/adding-a-decision-point.md; one example message, judge model not named here

## History
- 2026-11-18 b151: created from the mu repo study
