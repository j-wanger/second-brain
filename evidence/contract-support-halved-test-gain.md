---
name: "Without contract rules a test generator gained half and broke contracts more"
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Removing contract support halved a test generator's coverage gain on model-output code, and false positives were 14% with it against 25% without; the false positives were fixtures that broke production contracts.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: authors ran the evaluation and judged matches by hand
- notes/items/arxiv-org-abs-2610-04921.md: on 250 past bugs the generator found 43 against 2 for the best baseline, at $1.80 per bug; 88 new bugs, 69 confirmed by developers

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
- 2026-11-16 b42: bug-finding results from the same source added
