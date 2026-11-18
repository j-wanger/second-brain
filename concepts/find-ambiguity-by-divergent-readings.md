---
name: Find ambiguity by where independent readings diverge
aliases: [semantic clustering of samples, divergence-based ambiguity detection]
kind: pattern
parent: ask-before-acting-when-ambiguous
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: deterministic-baseline-first, type: borrows_from, why: "an execution diff decides ambiguity instead of a model's opinion"}
status: dropped
demoted_to: find-ambiguity-by-divergent-readings
---
Applied to finding the gap: produce several independent readings of the task, such as sampled implementations, and look for inputs where their behaviour diverges. Asking a model whether the text is ambiguous works worse.

## Implementations
- notes/items/arxiv-org-abs-2505-07270.md: SpecFix samples 20 programs per description, clusters them by output on generated inputs, and flags the description when more than one cluster appears
- notes/items/arxiv-org-abs-2505-07270.md: an intent with two readings can turn a missed bug into a spec defect, so audit intents this way before scoring test designers (unmeasured)
- bound: notes/items/arxiv-org-abs-2505-07270.md: the method needs code that runs on its own and some near-correct candidates; a brief that does not compile cannot be clustered by execution
- bound: notes/items/arxiv-org-abs-2505-07270.md: picking the largest example-consistent cluster takes the majority reading and can lock in a wrong one when no example decides it (unmeasured)
- notes/items/arxiv-org-abs-2505-07270.md: give a test designer a few inputs where plausible readings diverge, without saying which is right, to push tests toward boundary cases (unmeasured)
- notes/items/arxiv-org-abs-2604-21505.md: run the builder on an intent several times against fixed tests and compute the conflict rate, as a one-time audit before the bench is frozen (unmeasured)
- notes/items/arxiv-org-abs-2604-21505.md: read a conflict rate only against the rate on a known-clear spec at the same temperature (unmeasured)
- notes/items/arxiv-org-abs-2604-21505.md: a test failing on a known-correct implementation may trace to an ambiguous spec sentence, not a weak test writer (unmeasured)
- notes/items/gh-msv-lab-specfix.md: the SpecFix artifact repo: ambiguity is disagreement among independent readers, measured by behaviour, not a judge asked whether the text is clear
- bound: notes/items/gh-msv-lab-specfix.md: repairing toward the largest cluster can lock in a popular wrong reading; the reference must be the owner's intent or a hidden oracle (unmeasured)
- notes/items/gh-msv-lab-specfix.md: hand a test designer the inputs where sampled implementations disagree (inferred, untested)
- notes/items/gh-msv-lab-specfix.md: a cross-model experiment checks that a description repaired with one model also helps another (no number in the note)
- notes/items/arxiv-org-abs-2404-10100.md: 100 sampled programs and 50 generated tests per task are cross-executed; disagreement among programs marks what the intent leaves open
- bound: notes/items/arxiv-org-abs-2404-10100.md: pruning candidates hard on one answer lets a single wrong answer delete every correct candidate; rank them instead (unmeasured)
- notes/items/arxiv-org-abs-2601-20789.md: an independent agent given only a brief could rebuild a known reference patch, and line recall against it would score whether the brief carries enough intent (inferred, untested)
- notes/items/arxiv-org-abs-2603-17150.md: a prompt-only form: one designer lists points where two reasonable implementations would differ, with no independent readings (the case to avoid; inferred, the paper gives no evidence)

## History
- 2026-11-16 b26: created from SpecFix; child of ask-before-acting-when-ambiguous (detection of the specific unknown before asking)
- 2026-11-16 b26: refined with Orchid; statement unchanged; three findings and a technique attached
- 2026-11-16 b46: refined with the SpecFix repo; reader-answers-clustered-per-question (technique) and test-clusters-match-symbolic-clusters (evidence+) attached; statement unchanged
- 2026-11-16 b49: Implementations line and ask-the-most-splitting-test from TiCoder; statement unchanged
- 2026-11-16 b49: bound line from TiCoder; statement unchanged
- 2026-11-16 f-b46: three SpecFix-artifact lines removed (verifier b46, logs 6692, 6694, 6695): the bound and the test-designer line duplicate lines from the SpecFix paper note, and the cross-model experiment is about repair transfer with no result; statement unchanged
- 2026-11-17 b75: refined with the SERA paper; statement unchanged
- 2026-11-17 b79: refined with the Intent Formalization paper; statement unchanged
- 2026-11-17 b79: rated-ambiguity-did-not-predict-accuracy (evidence+) attached from the business-requirements oracle pilot; statement unchanged
- 2026-11-17 f-b79: Intent Formalization line recast as the case to avoid (verifier b79, log 12147): a prompt-only list from one designer drops the independent readings; statement unchanged
- 2026-11-18 b143: refined with the SpecFix repo study; statement unchanged
- 2026-11-18 f-b143: msv-lab__SpecFix line removed (verifier b143, log 19339): the same repository's same claim is already cited on this item (gh-msv-lab-specfix)
- 2026-11-18 c: demoted to technique find-ambiguity-by-divergent-readings on surface-unstated-cases-before-done: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
