---
id: verification/3
theme: verification
question: What the checker is given
status: proposed
ideas:
- batch-judgments-by-shared-evidence
- check-properties-over-the-trace
- checker-kind-follows-the-spec-form
- checker-sees-intent-not-code
- diff-only-review-misses-outside-knowledge
- judge-criteria-over-judge-model
- scope-model-reviewer-to-narrow-checks
- vary-what-should-not-matter-to-a-judge
---
**Default:** Split by role. A test writer or oracle gets intent and interface, not the implementation: one shaped by the code encodes its bugs, and warning it the code may be buggy does not help [[checker-sees-intent-not-code]]. A reviewer gets the intent, the interface and the knowledge outside the diff that its checks need [[diff-only-review-misses-outside-knowledge]], plus narrow, named checks instead of an open request [[scope-model-reviewer-to-narrow-checks]]. Pick the checker's kind by how correctness is stated: example tests for one expected output per input, property checks over generated inputs for a relation across inputs [[checker-kind-follows-the-spec-form]]. For a model judge, spend the strong model on the criteria [[judge-criteria-over-judge-model]], and swap order and hide authorship, trusting only verdicts that hold [[vary-what-should-not-matter-to-a-judge]].
**Why:** Tests from a designer who never saw the code were more accurate [[blind-test-designer-more-accurate]]. In this store's runs, named checks raised a verifier's catches on fresh subtle errors [[lens-verifier-gain-replicated-on-fresh-plants]].
**Changes when:** Documentation is thin: showing the reference code helped only where docstrings were thin [[reference-code-helped-only-thin-docstrings]]. Exception: in another model family the same checks also raised catches, but they raised false alarms more [[other-family-lens-verifier-low-precision]].

## History
- 2026-11-23: extracted verbatim from themes/verification.md section 3; ideas placed by the principles dry run (review/principles/)
