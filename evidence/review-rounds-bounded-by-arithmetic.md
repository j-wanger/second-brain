---
name: Bound review rounds by a loop cap and severity arithmetic
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Cap repair loops at 5. Decide a follow-up review by arithmetic on patched severities (first pass: a high or two mediums; later passes: a high), never by patch volume, and keep logged verdicts when location, claim and code are unchanged.

## Sources
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD bmad-build-auto step-04-review.md, the unattended form

## History
- 2026-11-16 b45: created from BMAD-METHOD
