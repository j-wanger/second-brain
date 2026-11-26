---
id: verification/1
theme: verification
question: What does done mean, and when is it agreed?
principle: Before work starts, agree in writing what done means, how it will be checked and whether the work should exist at all, and grade the work against that agreement.
check: 'Sample 5 recent delegated tasks. For each, find a written record dated before the first work action holding: done criteria, how each is checked, a list of cases the task left unstated, a declared file set, and a premise check quoting the owner''s request. PASS: all five fields in every sampled task, and mid-run readings are recorded and appear in the checker''s verdict. PARTIAL: criteria and check method present, but the premise check, unstated cases or file set missing. GAP: no written done criteria before work starts.'
status: proposed
ideas:
- agree-done-before-work
- completeness-query-before-work
- review-checks-correctness-not-need
- surface-unstated-cases-before-done
- flag-unrequested-changes
loose: []
from:
- verification/1
audit: passes
---
**Default:** Before work starts, agree in writing what done means, how it will be checked and whether the work should exist at all, and grade the work against that agreement. The maker proposes the criteria, the check, the cases the task leaves unstated and a declared file set; the checker tests the premise against the owner's own words before agreeing. A case first met mid-run follows [decision: "What does the agent do when task information is missing or ambiguous?"], and the checker grades the reading the agent recorded. The agreement fixes what is checked, not which test bytes the maker may run: acceptance still uses tests the maker's loop never ran, per [decision: "What does a revision loop get back from a check, and what decides acceptance?"].
**Why:** Model reviewers check whether code is correct, not whether it should exist, so a wrong premise passes every later review. Agents fix a named defect far more often than they notice an unnamed one, and make changes the task did not ask for.
**Changes when:** Asking the maker to list unstated cases hurts a given model on your runs (it helped some models and hurt others): drop that step for that model.

## Open
- Cross-reference note 2026-11-26 for the owner-approved context-engineering/8 (sources/owner/2026-11-26-walkthrough-context-engineering-8-missing-information.md): that decision now governs missing or ambiguous information found before work starts as well as mid-run, and this decision's pending agreement does not impose a new record or form on it or block a default it permits. Flagged for this decision's own turn, not adopted here; its substantive policy is unchanged and pending.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-26: Open note added on the owner-approved context-engineering/8; body and audit unchanged.
