---
name: Whether an available skill fired depended on the task's shape
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: keep-loaded-context-small, as: mixed}
---
Across 40+ runs with candidates pasted inline, a listed skill was never invoked. In a cold run it fired 2/3 on a conversational ask with code on disk, 3/3 on its description's trigger language, and 0/3 inline.

## Sources
- sources/repos/trailofbits__skills.md: plugins/variant-analysis/evals/README.md; Opus 5; baselines already scored 1.00, so the delta was saturated; the trigger table comes from one cold run of 9 runs

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
- 2026-11-18 f-b160: evidence- added on small-always-loaded-layer (verifier b160, log 21339): zero invocations in 40+ runs is the idea's failure case, on-request content not fetched, as skills-uninvoked-despite-prompt and skill-invocation-46-to-99-percent are filed; evidence+ kept for the trigger-language result
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
- 2026-11-19 b169: moved from keep-loaded-context-small to separate-retrieval-from-use (consolidation): the listed skill was never invoked: a never-read failure
- 2026-11-19 f-b169: verifier b169 (log 22762): restored to keep-loaded-context-small (mixed, as owner-ruled), kept on separate-retrieval-from-use: a never-invoked listed skill is the fetch-condition failure of the absorbed small-always-loaded-layer
