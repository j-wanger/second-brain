---
name: One agent holding the bug-class list matched a multi-agent review pipeline
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
One agent handed the bug-class list inline, at 198K tokens, matched and beat a multi-agent review pipeline at 1.07M; a bare single prompt once beat the pipeline on recall at a ninth of the cost.

## Sources
- sources/repos/trailofbits__skills.md: plugins/c-review/AGENTS.md; against the pipeline's v1, not the current version; run counts and models not stated

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
