---
id: verification/2
theme: verification
question: Who checks, and how many
status: proposed
ideas:
- failures-correlate-across-models
- independent-verifier
- rerun-one-checker-and-merge
- union-of-checkers-catches-more
loose:
- failures-correlate-across-models
---
**Default:** Not the maker. Whoever judges whether work is right, including whether it is done, did not make it, and is measured by how often it passes wrong work [[independent-verifier]]. Run several checkers built by different methods and combine their findings, rather than only tuning one [[union-of-checkers-catches-more]]; reruns of one model checker can also find what one run misses [[rerun-one-checker-and-merge]].
**Why:** A pass stops the loop, so a false pass is silent and final. Differently built checkers miss different cases: a union of reviewer configurations found clearly more than the best single one [[complementary-reviewers-union]].
**Changes when:** Findings are merged with no selector: a second reviewer can add false findings faster than catches [[reviewer-union-lowered-f1]]. Exception: a checker weaker than the maker at the task added nothing; a plan critic helped only when it was the better planner [[plan-critic-helped-only-when-stronger]]. Whether a second model family counts as "built differently" is open (see Tensions).

## History
- 2026-11-23: extracted verbatim from themes/verification.md section 2; ideas placed by the principles dry run (review/principles/)
