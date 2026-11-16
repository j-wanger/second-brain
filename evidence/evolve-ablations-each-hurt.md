---
name: Each part of an evolutionary code search mattered
status: dropped
kind: finding
attached_to:
  - {to: search-from-an-archive, as: evidence+}
---
In an LLM-driven evolutionary code search, removing evolution, prompt context, meta-prompt evolution, full-file evolution or the large model each hurt; optimising several metrics together often helped the target metric by keeping more diverse good programs.

## Sources
- notes/items/arxiv-org-abs-2506-13131.md: AlphaEvolve ablations; magnitudes only in a figure, not checked by the note; domains with machine-checkable numeric scores

## History
- 2026-11-16 b16: created from AlphaEvolve
- 2026-11-16 f-b16: dropped; the ablations became a counted Implementations line on ablation-ladder (verifier b16: none removes the archive or diversity mechanism, so they do not test search-from-an-archive, and the diversity line has no numbers)
