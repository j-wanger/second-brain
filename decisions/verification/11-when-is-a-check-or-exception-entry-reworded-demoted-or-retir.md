---
id: verification/11
theme: verification
question: When is a check or exception entry reworded, demoted or retired?
principle: 'Retire, demote or reword each check and exception entry by a stated condition that code checks: unacted findings for a check, its exit condition for an exception.'
check: 'For each check that reports findings and each exception list (known flakes, skips, waivers), inspect the records. PASS: each check has a tracked acted-on share computed by code (for example a later revision touching the named file, or an explicit verdict) and a stated demotion threshold; each exception entry has an exit condition a script evaluates; no security or logic check was demoted without a current labelled score. PARTIAL: acted-on shares are tracked for some checks only, or some exception entries lack a checked exit. GAP: no check''s acted-on share is tracked, exception entries carry no exit conditions, or a security or logic check was retired on acted-on data alone.'
status: proposed
ideas:
- checks-judged-by-action
- exceptions-retire-by-check
- more-findings-dilute-each
loose: []
audit: passes
---
**Default:** Retire, demote or reword each check and exception entry by a stated condition that code checks: unacted findings for a check, its exit condition for an exception. Count a finding nobody acts on as a false positive whether or not it is right, track that share per check, and reword, demote or retire checks whose findings go unacted; measure the acted-on share against findings per review, since more findings may dilute each (correlational evidence). Each exception entry (known flake, skip, waiver) states when it retires, and a script checks that condition. Never demote a check for security or logic defects on acted-on data alone, since a right finding can be rejected: confirm with its labelled score under [decision: "How do you know a check can be trusted?"], which takes precedence.
**Why:** One large analyzer program judged each check by defects fixed, not reported, and put checks with a high not-useful rate on probation; checks that cry wolf teach people to bypass them. An exception with no checked exit goes stale unseen and keeps hiding what it covers, as skip lists that silently removed whole files' coverage did.
**Changes when:** The acted-on rate tracks the team or review UI rather than the check (many rejected bot comments were valid; acceptance moved with whether the UI forced a verdict, and forced resolution labels were mostly resolved), or the reader is a model that acts on most feedback: judge that check on labelled outcomes under [decision: "How do you know a check can be trusted?"] instead of on action.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
