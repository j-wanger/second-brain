---
name: Label a red test by ordered evidence rules, defaulting to unknown
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Label a failing test by ordered rules, first match wins: a pass on the same commit and variant means flaky; failing at main's last run for that variant means pre-existing; linked to the change means regression; otherwise unknown, low confidence.

## Sources
- notes/items/gh-pramodbasavarajmenasi-siftwise.md: core/triage.py, eight ordered rules; variants compared only with themselves; unmeasured

## History
- 2026-11-16 b38: created from siftwise
