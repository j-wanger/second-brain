---
name: "Check offline consolidation before staging it, for example on replayed tasks"
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
An offline pass that rewrites memory or skills does not by itself show the rewrite helps. Replaying relevant tasks under old and new text is one way to check it before staging; a concrete fix can be checked directly.

## Sources
- sources/repos/microsoft__SkillOpt.md: SkillOpt-Sleep mines a coding agent's sessions nightly, edits its memory and skill files, gates each change on replayed task performance and stages the result for the owner to adopt
- sources/repos/nicobailon__skill-diet.md: skill edits are scored on eval tasks written before the change, with about a third held back unrun until the end; a model-specific fix ships only if no other model gets worse (unmeasured)

## History
- 2026-11-18 c: demoted from idea gate-consolidation-on-replayed-tasks: 'Replay held-out tasks under old and new text and stage only changes that score better' carries out 'Confirm changes by that agent's own runs' for memory rewrites; its parent capture-now-organize-later does not decide acceptance, but select-changes does.
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md) (the 2026-11-18 agreement record, which matches the dropped concepts/ archive, preserved; direct edit, no proposal); Atlas recording at the improving-the-harness theme closeout.
