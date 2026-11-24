---
id: verification/2
theme: verification
question: Who checks the work, and what are they given?
principle: Have a checker other than the maker judge the work, deriving its expectations from intent, not the maker's code, trace or conclusions, and track how often it passes wrong work.
check: 'Inspect the checking pipeline and each checker''s input. PASS: the verdict comes from an agent or process other than the maker (separate context, no shared conversation); the test writer''s input holds spec and interface signatures but no implementation file contents and no maker log, reasoning or conclusions, and a test plan with inputs and expected values predates the test code; each reviewer prompt lists named checks and includes context from outside the diff; a dated false-pass rate on planted or labelled wrong work exists; where checkers or reruns are merged, a selection step (dedupe, rank or filter) sits between their union and the reported findings and each added checker''s extra catches and false alarms are recorded. PARTIAL: a separate checker exists but the maker''s code, log or reasoning is in a test writer''s input, or no false-pass rate is measured, or a union has no selector. GAP: the maker grades its own work, or the checker gets only the maker''s diff and the maker''s
  explanation.'
status: proposed
ideas:
- independent-verifier
- union-of-checkers-catches-more
- rerun-one-checker-and-merge
- failures-correlate-across-models
- checker-sees-intent-not-code
- diff-only-review-misses-outside-knowledge
- scope-model-reviewer-to-narrow-checks
- generated-test-oracles-fail-last
- plan-tests-before-test-code
- gather-facts-blind-to-the-goal
loose: []
from:
- verification/2
- verification/3
audit: passes
---
**Default:** Have a checker other than the maker judge the work, deriving its expectations from intent, not the maker's code, trace or conclusions, and track how often it passes wrong work. Give each reviewer narrow named checks plus the context from outside the diff those checks need (callers, configs, related files); a test writer lists tests with inputs and expected values before writing test code and never reads the code under test. Add a differently built checker or a rerun only if, on your runs, it adds more catches than false alarms, and merge findings through a selector; models tend to fail on the same tasks, and a cross-family pair caught only 0.012 more than a same-family pair, so neither guarantees independent misses. A checker is not an agent continuing the work, so the full-trace handoff in [decision: "What does an agent continuing another's work receive?"] does not apply to it.
**Why:** A pass ends the loop, so a false pass is silent and final, and a test writer shaped by the implementation encodes its bugs (warning it the code may be buggy does not help). A union of differently configured reviewers found clearly more than the best single one, but merging without a selector can add false alarms faster than catches.
**Changes when:** An added checker is weaker than the maker at the task (a plan critic helped only when it was the better planner): drop it. Documentation is thin (reference code helped spec writing only where docstrings were thin): show reference code there. Named checks raise false alarms faster than catches for your model family on your runs: measure precision before adopting them.

## Open
- Conflict (review-surface/2 (and review-surface/1) vs verification/2): A person is the checker for an agent's change. Under review-surface/2 that person first sees the agent's own summary, with the maker's full trace one step away, and under review-surface/1 the agent's explanation may sit beside the output. verification/2 requires the checker to derive expectations from intent, not from the maker's code, trace or conclusions, and its GAP clause scores 'the checker gets only the maker's diff and the maker's explanation'. A review surface that complies with review-surface/2 therefore feeds the human checker the maker's conclusions first. One decision has to say whether a human reviewer counts as verification/2's checker and, if so, which layer comes first.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
