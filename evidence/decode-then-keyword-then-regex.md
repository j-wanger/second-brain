---
name: Decode, pick detectors by keyword, then run each detector's anchored regex
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Decode each chunk (base64, UTF-16, escaped unicode, HTML), run one keyword pass to pick candidate detectors, then run each candidate's prefix-anchored regex.

## Sources
- notes/items/gh-trufflesecurity-trufflehog.md: pkg/engine/engine.go, pkg/decoders and an Aho-Corasick keyword pass; read, not run
- notes/items/gh-betterleaks-betterleaks.md: Betterleaks runs one Aho-Corasick pass over rule keywords and a rule's regex only when its keyword appears (decoding not studied)
- notes/items/gh-gitleaks-gitleaks.md: gitleaks reruns its rules on decoded base64, hex, percent and unicode text up to depth 5, after an Aho-Corasick keyword prefilter (read in code)

## History
- 2026-11-16 b47: created from the TruffleHog study
- 2026-11-16 b64: Sources line from the Betterleaks code study
- 2026-11-16 b68: Sources line from gitleaks
