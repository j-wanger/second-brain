---
name: A query-aware text compressor kept far more buried answers than truncation
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A query-aware extractive compressor kept ~94% of buried SQuAD answers at 30% size against ~36% for truncation or random selection; adding segmentation for Chinese raised CMRC2018 retention from 34% to ~91%.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: CHANGELOG and text_crusher_quality_eval.py; retention of the gold string only, no model answering; sample size not stated

## History
- 2026-11-17 b130: created from the headroom repo study
