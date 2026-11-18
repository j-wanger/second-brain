---
name: "Condense each command's output before the agent sees it, with tiered fallback"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Rewrite the agent's shell commands through per-command filters that condense output, such as parsing a test runner's JSON to counts and failure details, falling back to regex and then truncated passthrough when parsing fails.

## Sources
- notes/items/gh-rtk-ai-rtk.md: one CLI's filters; read, not run; the note infers trimming may drop the exact line a fix needs, which must be measured
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice keeps 130 per-command JSON rules (match, skip and keep regexes, head and tail counts, a larger failure window), overridable by user and project layers, and a compound command drops to the generic fallback
- sources/repos/sverweij__dependency-cruiser.md: a PreToolUse hook with a 5-second timeout routes every agent shell command through rtk; the saving is the tool's claim, not measured here
- sources/repos/vincentkoc__tokenjuice.md: src/rules/*.json: per-command rules drop boilerplate, count facts by regex and keep head and tail slices, more on a non-zero exit (git status 10/4, 12/12 on failure) (unmeasured)

## History
- 2026-11-16 b14: created from rtk
- 2026-11-17 b83: Sources line added from tokenjuice
- 2026-11-18 b158: Sources line from the dependency-cruiser repo study; statement unchanged
- 2026-11-18 b162: Sources line from a second tokenjuice note; statement unchanged
