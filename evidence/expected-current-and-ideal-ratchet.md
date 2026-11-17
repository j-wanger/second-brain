---
name: Keep failing cases with current and ideal outputs as a ratchet
kind: technique
attached_to:
  - {to: bad-runs-become-regression-cases, as: technique}
  - {to: exceptions-retire-by-check, as: technique}
---
Keep each known failing case as a folder holding its inputs, the current output and the ideal output; a runner sorts each run into fails as before, now correct, or fails differently, and fails differently blocks.

## Sources
- notes/items/codeberg-org-mergiraf-mergiraf.md: tests/failing.rs with ExpectedCurrently and ExpectedIdeally files

## History
- 2026-11-17 b84: created from mergiraf
