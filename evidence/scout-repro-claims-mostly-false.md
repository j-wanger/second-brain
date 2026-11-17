---
name: A small searcher's claimed reproductions were mostly false when replayed
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Of 266 handoffs from a 7B search agent, 249 claimed a verified bug reproduction; replaying each in the task sandbox found 50 (20%) genuine and 174 (70%) false. Forced handoffs were 9% genuine against 22% for spontaneous ones.

## Sources
- sources/repos/TransformerOptimus__superscout.md: SuperScout results; one model, one sampled draw; falsity judged by the exit-code gate; no pass-through arm, so the guard's effect on solve rate is inferred
- conflicts with: exit-code-gate-stripped-real-repros

## History
- 2026-11-17 b107: created from the SuperScout repo study
