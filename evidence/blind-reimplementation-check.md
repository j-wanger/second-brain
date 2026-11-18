---
name: Trace every graded assertion to the text, then grade a blind implementation
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Rewrite each task statement so every graded assertion traces to a sentence in it. A second engineer then implements the task blind from the text, and the hidden tests must grade that attempt.

## Sources
- notes/items/gh-scaleapi-swe-bench-pro-os.md: SWE-bench Pro V2 rewrote 529 problem statements this way; the note proposes mapping each planted bug to a requirement sentence; unmeasured
- sources/repos/scaleapi__SWE-bench_Pro-os.md: repo study, V2 README: 529 statements rewritten, each correction implemented blind by a second engineer and graded by the task's hidden tests; unmeasured

## History
- 2026-11-16 b23: created from SWE-bench Pro
- 2026-11-18 b154: Sources line from the SWE-bench Pro repo study; statement unchanged
