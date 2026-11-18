---
name: Drop a model-proposed fact not found verbatim in the source
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
When a model proposes facts from a transcript, such as tool names the session used, a deterministic check drops any that do not appear verbatim in the transcript.

## Sources
- notes/items/arxiv-org-abs-2611-02440.md: Sec. 3.2, environment construction
- notes/items/gh-kunchenguid-backpass.md: an extracted item survives only if its quote, 8 or more characters, appears in the distilled trace after whitespace folding; skipped when the model opened the raw transcript
- sources/repos/kunchenguid__backpass.md: src/analyze.js; quoteless items and quotes under 8 characters or absent from the whitespace-folded trace are dropped and counted (unmeasured)

## History
- 2026-11-16 b27: created from SessionFarmer
- 2026-11-16 b31: Sources line from backpass; statement unchanged
- 2026-11-18 b136: Sources line added from the backpass repo study
