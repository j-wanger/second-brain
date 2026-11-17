---
name: A test generator for model-output code found far more past bugs than baselines
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
On 250 past bugs in model-output-reading code, a contract-aware test generator found 43 against 2 for the best baseline, at $1.80 per bug; it also found 88 new bugs, 69 confirmed by developers.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: authors ran the evaluation; measures the whole generator, not one component

## History
- 2026-11-16 f-b42: created from the LLM-dependent harness testing paper (verifier b42, log 5987), moved from a Sources line on contract-support-halved-test-gain
