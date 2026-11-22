---
type: run
id: check-rule-change-windows
preregistered: false
tests: [compare-like-windows, grade-by-world-evidence, small-gaps-need-intervals]
feature: process-audits
artifacts: [scripts/measure.py]
status: done
---
## Question
Process audits change the briefs and lint, and a change has counted as done when the text changed. Did any of the recorded changes to PROCESS.md or VERIFY.md move the verifiers' wrong-verdict rate on comparable batches?

## Design
Exploratory, not preregistered. `./sb measure --compare FILE` groups batches by FILE's hash in their manifest and, at each change, compares up to 8 batches either side with the same source type and verifier mode, by kind of failure, with Wilson intervals and a Newcombe interval on the difference. Run on PROCESS.md and VERIFY.md on 2026-11-22.

## Results
- PROCESS.md, change at b51 (research notes, two merged runs; b43-b50 against b51-b58): wrong verdicts fell from 16% to 10% (difference -6.5 points, interval -9.3 to -3.8), all of it in support errors (9% to 3%, -6.4, interval -8.4 to -4.4); use errors did not move.
- The PROCESS.md text change at b51 was small (lines past the counted ones may be 40 words, not 30). It landed together with lossless cap repair (fitcap reorders lines instead of anyone shortening them) and "+N more" lines no longer counting against the cap (commits 29c10367, df40e62a, 88012a00). Taken together, these removed the pressure to cut words from lines to fit the cap, the likely route by which qualifiers were dropped. The measure cannot separate them.
- PROCESS.md at b95 (repo studies start) and VERIFY.md at b95: no measured effect (wrong 10% to 12%, interval -0.7 to +5.7).
- Changes from b166 on fall on promotion, consolidation and owner batches of different kinds, one to six batches a side; most intervals span zero. VERIFY.md at b169 shows placement errors falling and use errors rising, but those verdicts come from the brief that changed.

## Limits
Windows are consecutive batches: source order, store size and other harness changes move with them. The b51 drop is attributed to the cap changes as a group, not to one of them. Rates on a VERIFY.md change measure the checker as much as the work.

## For each idea
- compare-like-windows: supports: the same-type, same-mode windows found one rule-change effect clear of noise and showed the others within noise.
- grade-by-world-evidence: supports: one fix group is now shown by the measure to have cut the failure it targeted; the rest were counted done on text change alone.

## History
- 2026-11-22: run and written
