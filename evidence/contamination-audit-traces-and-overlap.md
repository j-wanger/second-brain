---
name: Audit a run for contamination by request log, tool-call scan and code overlap
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Run the agent behind an allowlist proxy that logs every request, then scan every tool call in every transcript for network use, forbidden paths and held-out eval reads, and flag code lines found only in forbidden sources.

## Sources
- notes/items/gh-caoshiyi-eat.md: EAT cleanroom/, audit_clean_traces.py, audit_code_overlap.py

## History
- 2026-11-16 b53: created from EAT
