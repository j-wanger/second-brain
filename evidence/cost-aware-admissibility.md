---
name: Admit a candidate only past the noise band, and only if its gain pays for its tokens
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Set the noise band at 2 standard deviations of the null difference from base reruns. Above it, relative token increase must stay within beta0 + beta1 * gain; inside it, admit only a token saving or a new structural component.

## Sources
- notes/items/gh-google-research-rrsi.md: rrsi/selection.py and calibrate.py; a fixed band (0.017 for coding) is the fallback, which the note judges weaker than an exact sign test on paired outcomes

## History
- 2026-11-16 b21: created from RRSI
