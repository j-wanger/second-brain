---
name: Count a finding nobody acted on as a false positive
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
An effective false positive is any finding nobody took positive action on: a misunderstood real bug counts, and a wrong report that was fixed anyway does not.

## Sources
- notes/items/doi-org-10-1145-3188720.md: Terminology section

## History
- 2026-11-16 b11: created from the Google static analysis study
