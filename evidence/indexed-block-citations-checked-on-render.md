---
name: Judge cites indexed transcript blocks; code checks each range against the rendered text
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Render a transcript as indexed blocks; the judge cites each claim by block ID and word-for-word text range. Code checks each range against the exact text the judge saw and downgrades an unfound range to block-only before storage.

## Sources
- sources/repos/TransluceAI__docent.md: transcript.py citation rules and remove_invalid_citation_ranges.py, which renders blocks with the same formatter the judge saw and matches whitespace-flexibly; unmeasured

## History
- 2026-11-17 b107: created from the Docent repo study
