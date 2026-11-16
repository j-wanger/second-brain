---
name: Very few tests ever caught a real breakage
kind: finding
attached_to:
  - {to: note-is-a-bet, as: evidence+}
---
Of 5.5M affected test targets, 63K ever failed; after removing flakes, 1.23% ever caught a real breakage or fix, and 91.3% never failed.

## Sources
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: Memon et al. 2017, Sections III-IV, followed from the chapter; Google's repository and test graph
- notes/items/doi-org-10-1109-icse-seip-2017-16.md: the paper itself, Table II; one month, one company; under 0.5% of targets failed per change (Table I)

## History
- 2026-11-16 b32: created from the Google SWE book ch. 23
- 2026-11-16 b35: Sources line added from the TAP paper read in full
