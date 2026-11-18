---
name: Self-review recovered no failures; a false reject broke correct answers
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
  - {to: independent-verifier, as: evidence+}
  - {to: self-correction-needs-external-signal, as: evidence-}
---
On 86 first-try failures, self-review recovered 0 of 86 and declared them verified; a true outside reject recovered 0.64. A reject sent regardless of truth recovered 0.12 and broke 77 of 114 correct answers.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: one rounding task, n=200, mostly one small model; the spec never states the convention, so the 0 is partly built in
- sources/repos/veriker__admit-only-what-rederives.md: exp_z5/SYNTHESIS_RD.md: n=200 paired, haiku-4-5, budget 4, bare-reject gate only

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
- 2026-11-18 b162: Sources line from a second note on the same repo; statement unchanged
