---
repo: egnaro9__evalmut
url: https://github.com/egnaro9/evalmut
commit: ad9c8ead76ec015012275e794cfb6eea2c8402b6
studied: 2026-11-16
files_read: [README.md, paper/evalmut.md, external/FINDINGS.md, HOLDOUT_PROTOCOL.md, STATUS_AUDIT.md, evalmut/runner.py, evalmut/diff.py, evalmut/operators.py]
---
A deterministic mutation-testing tool for LLM eval graders: it injects defects of known polarity into outputs a grader passes and reports graders that still pass wrong outputs (blind), fail equivalent ones (brittle), or pass blank/garbage (vacuous), with no LLM judge.

## Items

### 1. idea: Measure an eval grader by mutation testing, but only with mutants whose wrongness is provable from the case's reference; decline everywhere else instead of using an LLM judge to label mutants.
file: `paper/evalmut.md`
> Our contribution is a trade: we give up mutant *complexity* to buy
> mutant *provability*. Each mutation is a simple, deterministic transformation whose polarity — the
> mutated output is provably wrong (a **defect**) or provably still correct (an **equivalent**) — is
> established from the eval case's own ground truth, independent of the grader under test. An operator
> that cannot establish polarity for a case **declines**.
file: `README.md`
> > **It never infers a hole from a verdict flip. It infers a hole from
> > `(output-proven-wrong AND grader-passed)`, where wrongness is established against the
> > case's own ground truth. Independently of the grader being tested.**

### 2. idea: Test a grader in both directions: defects it must reject (blind spots) and equivalent outputs it must still accept (brittle spots), since a false-positive check gets loosened until it stops catching real failures.
file: `README.md`
> - **Blind spot**: a real defect ships green. Inject a *wrong* output; a sound grader
>   must reject it. If it passes, the check is present and broken.
> - **Brittle spot**: a correct output gets flagged. Inject an *equivalent* change (a
>   trailing disclaimer after a complete answer, cosmetic whitespace, a JSON code fence);
>   a sound grader must still pass it. If it fails, the check false-positives, and a
>   false-positive check is quietly recalibrated until it stops catching the real thing.

### 3. technique: The runner refuses to mutate any case whose grader does not pass (or raises on) its own reference output, collecting these as baseline failures rather than silently skipping.
file: `evalmut/runner.py`
> if not baseline.passed:
>         raise BaselineError(
>             f"case {case.name!r}: grader {baseline.grader_id!r} fails its own reference "
>             f"output ({baseline.detail}). Fix the reference or the grader before mutating."
>         )

### 4. technique: Run-to-run diffs key on (case, operator) and classify a vanished hole as "no longer tested" separately from "fixed", so deleting cases or narrowing declarations cannot pass as eval improvement.
file: `evalmut/diff.py`
> Both make the hole count fall. Both make the score rise. A diff that reports them together as
> "1 hole fixed" would be laundering exactly the way this tool exists to catch, and it would be
> laundering the tool's OWN numbers, which is worse. So every transition is keyed on
> (case, operator) and classified by what the outcome DID, and the summary never merges a fix with
> a disappearance.
file: `evalmut/diff.py`
>     "no_longer_tested": ("No longer tested", False, True,
>                          "the hole is gone from the report because the operator stopped "
>                          "APPLYING, not because anything was fixed. The score improved by "
>                          "asking a smaller question."),

### 5. finding: On ports of six promptfoo deterministic assertions, mutation score was 45.5% (5 caught / 11 applied; 79 n/a) with 6 holes: contains/icontains blind to negation, keys-only is-json blind to wrong values, word-count vacuous; regex and equals were sound.
file: `external/FINDINGS.md`
> **Run** (deterministic — identical across 3 runs):
file: `external/FINDINGS.md`
>   mutation score    45.5%   (5 caught / 11 applied; 79 n/a)
>   holes            6  (2 vacuous, 2 blind, 2 coverage-gap)
file: `external/FINDINGS.md`
> - **Faithful port.** Findings are facts about promptfoo's *documented* assertion semantics, reproduced
>   in `promptfoo_assertions.py` with every gradecore divergence annotated. They are not claims that
>   promptfoo is buggy — `contains` *should* be a substring test; the finding is that **using a weak
>   assertion as a correctness gate inherits a blind spot**, and evalmut surfaces exactly which.
limits: six checks written by the author against ports of promptfoo's documented rules (docs fetched 2026-08-08), not promptfoo itself; deterministic, identical across 3 runs; probes only shallow syntactic/structural failure modes per the paper's limitations.

### 6. finding: Eight rounds of adversarial cold review by independent agents drove the tool's own false-hole count from about a dozen at the peak to zero by round six on well-formed suites, held through rounds seven and eight; ninety regression tests pin them.
file: `paper/evalmut.md`
> Over **eight rounds of adversarial cold review**
> (independent agents instructed to find any hole-that-is-not-a-hole, each finding reproduced by a
> runnable script and independently triaged against source), we drove the false-positive count down and
> fixed every confirmed instance, pinning each with a regression test. The early rounds surfaced the bulk
> of the defects — on the order of a dozen confirmed false holes at the peak. By round six the count of
> tool-fault false positives on a *well-formed* suite — one whose declarations are consistent with its
> graders — had reached **zero**, and it held through rounds seven and eight, which surfaced only
> *gate-symmetry* issues that bite a deliberately-misdeclared case, never a well-formed one. The
> regression suite now pins **ninety** such tests, one per reviewed finding class.
file: `HOLDOUT_PROTOCOL.md`
> See the audit's item 2: independent review currently stands at zero.
limits: self-audit with agents, not human third parties; zero only for well-formed suites; paper snapshot dated 2026-08-08; the repo's status audit states independent review stands at zero.

### 7. finding: The repo's own dogfood run against its grading dependency scored 91.3% (42 caught / 46 applied; 223 n/a) with 4 holes (2 blind, 2 coverage-gap), labelling key-presence-only JSON checks coverage gaps rather than broken checks.
file: `README.md`
>   mutation score    91.3%   (42 caught / 46 applied; 223 n/a)
>   holes            4  (2 blind, 2 coverage-gap)
file: `paper/evalmut.md`
> the dogfood against its own dependency's graders (score 91.4%, three honest
> holes — one blind spot and two coverage gaps — zero false findings)
file: `STATUS_AUDIT.md`
> **Verified by counting.** 16 of 25 origins trace to Erik's own machinery
limits: the paper's dated snapshot gives 91.4% with three holes, so the number moved with the tool; the audit states all four surviving holes trace to the author's own corpus (16 of 25 operator origins internal).

### 8. instance: A self-published holdout hash is binding but not hiding; the protocol records who a seal is hidden from and seals a preregistered selection rule over future defect reports instead of a set the author has seen. (unmeasured)
file: `HOLDOUT_PROTOCOL.md`
> A hash published by the same person who revises the suite is **binding and not hiding.** It proves
> the holdout was fixed before the suite moved. It cannot prove the author never looked, because the
> author already holds the plaintext.
file: `HOLDOUT_PROTOCOL.md`
> A commitment over material that **does not yet exist** is hiding against everyone, including its
> author, because there is nothing to peek at. So instance 001 seals a **preregistered selection
> rule**: a predicate plus a cutoff, applied later to defect reports that had not been filed when
> the seal was made.
