---
id: verification/1
theme: verification
question: What done means
status: proposed
ideas:
- agree-done-before-work
- completeness-query-before-work
- review-checks-correctness-not-need
- surface-unstated-cases-before-done
---
**Default:** Before work starts, the maker proposes what done means and how it will be checked, and the checker agrees in writing, then grades against that [[agree-done-before-work]]. For a change spread over many sites, write into the task a query that returns nothing once the change is complete [[completeness-query-before-work]]. Check the premise at the same point, against the owner's intent [[review-checks-correctness-not-need]].
**Why:** Model reviewers check whether code is correct, not whether it should exist, so a wrong premise passes every later review and its tests make it look careful [[review-checks-correctness-not-need]]. In a many-site change, finding every site is the hard part.
**Changes when:** None tested yet; trial 5 decides [[agree-done-before-work]].

## History
- 2026-11-23: extracted verbatim from themes/verification.md section 1; ideas placed by the principles dry run (review/principles/)
