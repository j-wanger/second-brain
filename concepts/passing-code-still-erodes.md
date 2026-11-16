---
name: Passing code can still erode
aliases: [code sloppiness, verbosity and erosion]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: keep-detectors-out-of-the-objective, type: supports, why: "a structure measure stays a secondary signal; optimized directly, such as line count, it breaks"}
  - {to: deterministic-baseline-first, type: borrows_from, why: "the structure measure is plain code, not a model judge"}
---
Agent code can pass its tests while growing verbose and tangled across iterations, so a pass rate hides it. Track structure with a deterministic measure beside the pass rate.

## Implementations
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: SlopCodeBench scores passing agent checkpoints by verbosity (pattern-rule and clone lines over all lines) and erosion (complexity mass in branchy functions), not by a model judge
- notes/items/arxiv-org-abs-2607-18161.md: TRIM defines slop by behaviour, as lines of a passing patch that can be deleted while it still passes its tests, left over from failed attempts

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
- 2026-11-16 b12: unneeded-tool-passed-every-review (evidence+) and one-off-duplicate-test-scan (technique) attached; statement unchanged
- 2026-11-16 b13: refined with TRIM; removable-lines-in-passing-patches (evidence+), minimise-patch-by-removal and flag-files-outside-target-paths (techniques) attached; statement unchanged
- 2026-11-16 b14: pass-and-quality-moved-apart (evidence+) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b14: count-leftover-scratch-lines (technique) attached from the SlopCodeBench post; statement unchanged
