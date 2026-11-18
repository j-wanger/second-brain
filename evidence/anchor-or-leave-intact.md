---
name: Edit a prompt only at exact anchors; else leave it intact and say so
kind: technique
attached_to:
  - {to: edit-upstream-text-only-at-exact-anchors, as: technique}
---
To cut sections from another tool's prompt, find each by exact start and end strings; if either is missing, skip the cut, fall back to the least invasive mode, and report which section was not found, rather than guessing boundaries.

## Sources
- sources/repos/ZiChuanLan__pi-purge.md: pi-purge.ts anchors and the /purge status report; guards against a harness update rewording the sections; unmeasured

## History
- 2026-11-17 b109: created from the pi-purge repo study
- 2026-11-17 f-b109: moved from guard-fails-closed to the new idea edit-upstream-text-only-at-exact-anchors (verifier b109, log 15558): the prompt editor is not a guard, and the store_gap said no idea covered it
