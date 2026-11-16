---
name: Judge a check by whether its findings get acted on
aliases: [effective false positive, not-useful rate, check probation]
kind: principle
parent: note-is-a-bet
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: enforce-advice-at-action-points, type: supports, why: "a check placed where work happens is what gets acted on; this judges whether it was"}
  - {to: exceptions-retire-by-check, type: overlaps, why: "shared: entries in a rule or check list retire by a stated, checked condition; differs: here the condition is the measured rate of unacted findings"}
---
Applied to checks: count a finding nobody acts on as a false positive, whether or not it is technically right. Track that rate per check, and reword, demote or retire checks whose findings go unacted.

## Implementations
- notes/items/doi-org-10-1145-3188720.md: Google judges each analyzer by defects fixed, not reported; a Not useful click files a bug to the check's owner, and a high not-useful rate puts the analyzer on probation
- notes/items/doi-org-10-1145-3188720.md: check settings are per project, never per user, since per-user settings gave inconsistent views and lost trust (unmeasured)
- bound: notes/items/doi-org-10-1145-3188720.md: when the reader is a model, acted-on is a weak signal, since agents tend to act on most feedback (the note's inference, unmeasured)
- notes/items/arxiv-org-abs-2307-00714.md: where true positives are rare, even a fairly precise detector raises mostly false alerts, and a hook that cries wolf teaches bypass (the note's base-rate inference, unmeasured)
- notes/items/gh-binwiederhier-ntfy.md: pushing every builder step trains the owner to ignore alerts, so only a few events plus deadlines push (unmeasured)

## History
- 2026-11-16 b11: created from Lessons from Building Static Analysis Tools at Google; child of note-is-a-bet
- 2026-11-16 b12: refined with the secret-detection tools study; secret-scanners-mostly-false-alarms attached; statement unchanged
- 2026-11-16 b12: refined with ntfy; statement unchanged
