---
name: Running only tests near the change in the dependency graph missed no breakage
kind: finding
attached_to:
  - {to: validate-test-selection-against-full-suite, as: evidence+}
---
Breaking test targets sat within 10 dependency edges of the change; running only those saved 42% of resources and missed no breakage in the data.

## Sources
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: Memon et al. 2017; measured on Google's graph; misses from reads the graph cannot see would not be caught
- notes/items/doi-org-10-1109-icse-seip-2017-16.md: the paper itself, Figure 12: distance 6 cut about 55%; one month, and the authors doubt distance 10 generalizes beyond Google's graph

## History
- 2026-11-16 b32: created from the Google SWE book ch. 23
- 2026-11-16 b35: Sources line added from the TAP paper read in full
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: a selector replayed against history: saving beside misses
