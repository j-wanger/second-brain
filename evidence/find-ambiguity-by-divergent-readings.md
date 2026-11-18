---
name: "Find ambiguity by where independent readings diverge"
kind: technique
attached_to:
  - {to: surface-unstated-cases-before-done, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea find-ambiguity-by-divergent-readings, its lines kept verbatim"
---
Produce several independent readings of the task, such as sampled implementations, and look for inputs where their behaviour diverges. Asking a model whether the text is ambiguous works worse.

## Sources

- notes/items/gh-msv-lab-specfix.md: hand a test designer the inputs where sampled implementations disagree (inferred, untested)
- notes/items/arxiv-org-abs-2604-21505.md: read a conflict rate only against the rate on a known-clear spec at the same temperature (unmeasured)
- notes/items/gh-msv-lab-specfix.md: a cross-model experiment checks that a description repaired with one model also helps another (no number in the note)
- notes/items/arxiv-org-abs-2604-21505.md: a test failing on a known-correct implementation may trace to an ambiguous spec sentence, not a weak test writer (unmeasured)
- notes/items/arxiv-org-abs-2404-10100.md: 100 sampled programs and 50 generated tests per task are cross-executed; disagreement among programs marks what the intent leaves open
- bound: notes/items/arxiv-org-abs-2404-10100.md: pruning candidates hard on one answer lets a single wrong answer delete every correct candidate; rank them instead (unmeasured)
- notes/items/gh-msv-lab-specfix.md: the SpecFix artifact repo: ambiguity is disagreement among independent readers, measured by behaviour, not a judge asked whether the text is clear
- notes/items/arxiv-org-abs-2505-07270.md: SpecFix samples 20 programs per description, clusters them by output on generated inputs, and flags the description when more than one cluster appears
- bound: notes/items/arxiv-org-abs-2505-07270.md: picking the largest example-consistent cluster takes the majority reading and can lock in a wrong one when no example decides it (unmeasured)
- notes/items/arxiv-org-abs-2505-07270.md: give a test designer a few inputs where plausible readings diverge, without saying which is right, to push tests toward boundary cases (unmeasured)
- notes/items/arxiv-org-abs-2505-07270.md: an intent with two readings can turn a missed bug into a spec defect, so audit intents this way before scoring test designers (unmeasured)
- bound: notes/items/arxiv-org-abs-2505-07270.md: the method needs code that runs on its own and some near-correct candidates; a brief that does not compile cannot be clustered by execution
- bound: notes/items/gh-msv-lab-specfix.md: repairing toward the largest cluster can lock in a popular wrong reading; the reference must be the owner's intent or a hidden oracle (unmeasured)
- notes/items/arxiv-org-abs-2604-21505.md: run the builder on an intent several times against fixed tests and compute the conflict rate, as a one-time audit before the bench is frozen (unmeasured)
- notes/items/arxiv-org-abs-2603-17150.md: a prompt-only form: one designer lists points where two reasonable implementations would differ, with no independent readings (the case to avoid; inferred, the paper gives no evidence)
- notes/items/arxiv-org-abs-2601-20789.md: an independent agent given only a brief could rebuild a known reference patch, and line recall against it would score whether the brief carries enough intent (inferred, untested)
## History
- 2026-11-18 c: demoted from idea find-ambiguity-by-divergent-readings: owner accepted in chat 2026-11-18 (consolidation, governing-level test)
