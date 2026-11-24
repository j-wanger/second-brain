---
type: run
id: exp-name-scope-check
preregistered: false
tests: [deterministic-baseline-first, measure-checker-on-a-panel]
feature: process-audits
artifacts: [scripts/name_scope.py]
status: done
---
## Question
On the web batches b183-b189 the verifiers' most common wrong verdict was a finding whose short name claims more than its own statement: it drops "self-reported", "for certain task types", "reviewers who were uncomfortable" or a hedge. Telling the resolver about it in its brief did not stop it (b189). Can code that compares each finding's name with its statement flag these before a verifier runs?

## Design
- Check (scripts/name_scope.py): flag a finding when its statement contains a qualifier class its name lacks (hedge: can, may, often, some, mostly...; self-report: reported, perceived, rated...; simulated; sample: n=, one run, pilot, participants...; "X who"; subset: only, certain, some...; vendor/own study), or when its name has an absolute (all, never, always, every, any...) its statement lacks.
- Positives: findings judged wrong for support whose verifier reason mentions the name. Negatives: findings judged correct. Both from merged verdicts (review/verify-b*.jsonl), using the file as it was at the judged commit.
- Dev = batches before b183 (examined while tuning); held-out = b183-b189 (not examined). Not preregistered: the class list was written before measuring, but the two reduced variants were chosen after seeing dev false flags.

## Result
- Full class list: dev caught 5 of 12 name-wrong findings and flagged 38 of 110 correct ones; held-out caught 7 of 15 (0.47) and flagged 21 of 56 (0.38).
- Without the noisiest classes (sample, subset): held-out caught 4 of 15, flagged 12 of 56. Also without self-report: 3 of 15, flagged 5 of 56.
- The dev misses were semantic: a ranking widened to "last-tier", a result credited to one of several changes between two versions, a single-tool result stated for "any route". None carries a marker word. This matches exp-overstate-check (2 of 12 held-out caught) and exp-scope-drop-check.
- Limits: 27 positives in total; the label is noisy (two-run merge, wrong if either run says wrong).

## Decision
Not adopted as a gate or a lint warning: at useful recall it flags over a third of correct findings, and at a tolerable false-flag rate it catches a fifth. The script stays as an on-demand helper. Three word-list checks for overstatement have now failed the same way; the remaining options are structural (how names are made) or model-based (a cheap name-vs-source check), not more word lists.
