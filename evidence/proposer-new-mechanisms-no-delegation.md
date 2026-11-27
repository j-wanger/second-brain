---
name: "One loop's proposer builds new mechanisms and does not delegate"
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
One loop tells an agent proposer to build new mechanisms rather than parameter-only variants, which it reports mostly regressed or tied (unmeasured), to work in its main session so constraints are not lost in delegation, and to report past iterations.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/oa/engines/meta_harness.py; reports of at most 30 lines; per-example frontier winners read to design combinations; unmeasured
- sources/repos/proteus-evolve__Proteus.md: Meta-Harness PROPOSER.md; no subagents since constraints get lost, numbers-only variants rejected, mechanisms prototyped on real logged examples; unmeasured
- sources/repos/stanford-iris-lab__meta-harness.md: the text-classification SKILL.md; adds a mandatory self-critique re-read that rewrites a parameter-only system; the Terminal-Bench skill instead uses one subagent each for analysis and implementation (unmeasured)

## History
- 2026-11-17 b127: created from the GEPA repo study
- 2026-11-18 b150: Sources line from the Proteus repo study; statement unchanged
- 2026-11-18 b157: Sources line from the Meta-Harness repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
