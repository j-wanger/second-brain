---
name: "Bounded review steps cap the largest step, not the total"
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Reviewing 24 or 60 scripted files, bounded steps kept the largest step at 1977 estimated tokens against whole prompts of 36169 and 90061, but file steps cost more per review (45586 vs 36169); hunk steps cost 13250.

## Sources
- sources/repos/saphan-ai__proven.md: Proven docs/ARCHITECTURE.md table; scripted generator, not a model; tokens estimated as characters / 4; files of similar size; finding retention with a real model unmeasured

## History
- 2026-11-18 b154: created from the Proven repo study; attached both ways: per-step context shrank, total cost per review rose for file steps
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
- 2026-11-19 b169: moved from keep-loaded-context-small to fan-out-only-for-separable-work (consolidation): splitting a review into per-file steps cut the largest call but raised total cost, while hunk steps cut it: splitting pays only for some separations
- 2026-11-19 f-b169: verifier b169 (log 22680): moved from fan-out-only-for-separable-work to judge-part-changes-by-whole-run (evidence+): the bounded steps are sequential steps of one scripted review, not sub-agent fan-out; a cut in the largest step offset by a higher total is that idea's claim
