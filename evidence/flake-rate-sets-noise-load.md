---
name: Small per-test flake rates make most full runs red
status: dropped
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
At 0.1% flake per test and 10,000 runs a day, a team chases 10 flakes daily. With 5,000 test cases at an independent 0.01% flake rate, a full run is green about 61% of the time; at 0.1%, under 1%.

## Sources
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: Google SWE book ch. 11 as read by the note; the 5,000-case figures are the note's arithmetic assuming independent flakes, real rate unmeasured

## History
- 2026-11-16 b32: created from the Google SWE book ch. 23
- 2026-11-16 f-b32: dropped (verifier b32, logs 4229 and 4233): the ch. 11 example and the note's 5,000-case figures are calculations from assumed rates, not measurements; now an unmeasured gloss on the ch. 23 entry in checks-judged-by-action
