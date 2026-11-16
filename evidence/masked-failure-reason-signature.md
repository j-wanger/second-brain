---
name: Cluster failures by a masked reason signature
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Cluster failures by their error message with numbers, hex and base64 runs replaced by a placeholder and project masks applied, then hashed; a failure with no message gets no reason cluster. Masking every digit can merge distinct exit codes.

## Sources
- notes/items/gh-luci-luci-go-blob-main-analysis-readme-md.md: internal/clustering/algorithms/failurereason/failurereason.go, 16 bytes of a sha256; the exit-code merge is the note's inferred risk

## History
- 2026-11-16 b37: created from LUCI Analysis
