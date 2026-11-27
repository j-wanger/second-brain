---
id: verification/11
theme: verification
question: When is a check or exception entry reworded, demoted or retired?
principle: 'Retire, demote or reword each check and exception entry by a stated condition that code checks: unacted findings also judged low-value for a check, its exit condition for an exception.'
check: 'For each check that reports findings and each exception list (known flakes, skips, waivers), inspect the records. PASS: each check has a tracked acted-on share computed by code (for example a later revision touching the named file, or an explicit verdict), tracked apart from the shares of its findings judged valid and judged worth acting on (from labels or a sample), and a stated demotion threshold that applies only where findings are also judged low-value; each exception entry has an exit condition a script evaluates; no security or logic check was demoted without a current labelled score. PARTIAL: acted-on shares are tracked for some checks only, validity and value are not tracked apart from action, or some exception entries lack a checked exit. GAP: no check''s acted-on share is tracked, exception entries carry no exit conditions, or a check was retired on acted-on data alone with no judgement of its findings'' value (a security or logic check above all).'
status: proposed
ideas:
- checks-judged-by-action
- exceptions-retire-by-check
- more-findings-dilute-each
loose: []
audit: passes
---
**Default:** Retire, demote or reword each check and exception entry by a stated condition that code checks: unacted findings also judged low-value for a check, its exit condition for an exception. Track per check, separately, the share of findings that are valid, the share worth acting on and the share acted on: a finding nobody acts on is not thereby wrong. Reword, demote or retire a check whose findings go unacted only where they are also judged low-value; measure the acted-on share against findings per review, since more findings may dilute each (correlational evidence). Each exception entry (known flake, skip, waiver) states when it retires, and a script checks that condition. Never demote a check for security or logic defects on acted-on data alone, since a right finding can be rejected: confirm with its labelled score under [decision: "How do you know a check can be trusted?"], which takes precedence.
**Why:** One large analyzer program judged each check by defects fixed, not reported, and put checks with a high not-useful rate on probation; checks that cry wolf teach people to bypass them. Acted-on is not validity: a right finding can be rejected, and one bug finder reported the share of reports valid and the share worth reporting apart. An exception with no checked exit goes stale unseen and keeps hiding what it covers, as skip lists that silently removed whole files' coverage did.
**Changes when:** The acted-on rate tracks the team or review UI rather than the check (many rejected bot comments were valid; acceptance moved with whether the UI forced a verdict, and forced resolution labels were mostly resolved), or the reader is a model that acts on most feedback: judge that check on labelled outcomes under [decision: "How do you know a check can be trusted?"] instead of on action.

## Open
- Cross-reference note 2026-11-26: [decision: "How do you know a check can be trusted?"] is now owner-approved in chat (sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md; not yet recorded in the Atlas). It judges a check on what it accepts and rejects against independent expectations, in proportion to the consequences, with no mandatory scored panel for every check; this decision's references to a check's labelled score are read as that evidence. Its text is unchanged and nothing of this pending decision is adopted there.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-24: corrected after independent review: unacted findings no longer counted as false positives regardless of correctness; validity, actionability and acted-on share tracked apart, demotion only where findings are also judged low-value; security and logic exception kept
- 2026-11-26: Open section added with a note: verification/9 now owner-approved; compatible; main text, check, frontmatter and audit unchanged.
