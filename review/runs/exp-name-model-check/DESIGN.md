# exp-name-model-check (preregistered 2026-11-24, before any run)

Question: can a cheap model, given a finding's name, statement and the source quote it was filed from, flag names that claim more than the statement or the source, well enough to run at batch close?

Cases: cases.json (193): 27 positives (findings the merged verifiers judged wrong for support with the name in the reason; dev 12 before b183, held-out 15 in b183-b189) and 166 negatives (findings judged correct; dev 110, held-out 56). The file text is as it was at the judged commit. Agents see blind.json (no labels, shuffled).

Arms: Haiku (the cheap option) and Sonnet (to see what a stronger model buys), same prompt, cases split in 4 chunks each.

Adopt at batch close if, on held-out: recall >= 10/15 and false flags <= 6/56 (about 10%). Otherwise not adopted. Dev numbers are reported but do not decide.
