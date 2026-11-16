---
name: A small review budget recovered most known severe issues
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A reviewer spending a small fraction of the generator's tokens recovered a large share of known high-severity issues; more budget mostly improved calibration, and recall dropped faster on model-written code.

## Sources
- notes/items/alignment-openai-com-scaling-code-verification.md: OpenAI's Codex reviewer post, Figure 3; the test set holds only human-found issues, so new findings go unscored; figure values unverified

## History
- 2026-11-16 b32: created from OpenAI's code-verification post
- 2026-11-16 f-b32: moved from independent-verifier to cost-beside-accuracy (verifier b32, log 4239): the result is review budget against recall, not whether the checker is separate from the maker
