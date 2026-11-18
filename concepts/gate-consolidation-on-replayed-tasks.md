---
name: Gate offline consolidation on replayed tasks
aliases: [safe update rule for consolidation, validation-gated consolidation]
kind: process
parent: capture-now-organize-later
io: {input: "current memory or skill text and a candidate rewrite from an offline pass", operation: "replay held-out tasks under both and compare scores", output: "the rewrite staged for adoption, or rejected"}
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
  - {hub: store-fills-with-the-wrong-things, role: also}
relations:
  - {to: regularize-search-moves, type: overlaps, why: "shared: accept a text change only past a validation check; differs: that one regulates a harness search, this one the offline pass that rewrites standing memory"}
  - {to: induce-routines-from-successes, type: overlaps, why: "shared: organized lessons are tested against the raw runs before use; differs: that one distills successful runs into routines, this one gates an offline rewrite of standing memory on replayed tasks"}
status: dropped
demoted_to: gate-consolidation-on-replayed-tasks
---
Applied to consolidation: an offline pass that rewrites memory or skills does not show the rewrite helps. Replay held-out tasks under old and new text and stage only changes that score better.

## Implementations
- sources/repos/microsoft__SkillOpt.md: SkillOpt-Sleep mines a coding agent's sessions nightly, edits its memory and skill files, gates each change on replayed task performance and stages the result for the owner to adopt
- sources/repos/nicobailon__skill-diet.md: skill edits are scored on eval tasks written before the change, with about a third held back unrun until the end; a model-specific fix ships only if no other model gets worse (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study; consolidate-into-new-store-version and the other consolidation techniques write a new version with no check that it helps
- 2026-11-18 b144: refined with the skill-diet repo; statement unchanged
- 2026-11-18 f-b141: verifier b141 (log 19197): 'the gate guards weak targets most' removed, since a single-seed stress case and a confounded sweep dispute it; overlaps relation to induce-routines-from-successes added
- 2026-11-18 f-b148: gated-self-edit-loop-gained-on-fixed-set (evidence+) attached from the TDAD repo study (verifier b148 missed item); statement unchanged
- 2026-11-18 c: demoted to technique gate-consolidation-on-replayed-tasks on select-changes-with-the-deployed-agent: 'Replay held-out tasks under old and new text and stage only changes that score better' carries out 'Confirm changes by that agent's own runs' for memory rewrites; its parent capture-now-organize-later does not decide acceptance, but select-changes does.
