---
name: Trace every graded assertion to the text, then grade a blind implementation
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Rewrite each task statement so every graded assertion traces to a sentence in it. A second engineer then implements the task blind from the text, and the hidden tests must grade that attempt.

## Sources
- notes/items/gh-scaleapi-swe-bench-pro-os.md: SWE-bench Pro V2 rewrote 529 problem statements this way; the note proposes mapping each planted bug to a requirement sentence; unmeasured

## History
- 2026-11-16 b23: created from SWE-bench Pro
