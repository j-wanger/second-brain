---
name: Give the judge's byte budget to the files it needs first
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When verifier output files exceed a judge's byte budget, fill it in a fixed priority order: reward, then results and metrics, then test output, then the rest, not in sorted order.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: scripts/audit_common.py; plain sorted order spent the 60 KB budget on anti-cheat and early test reports, so the files the judge's schema asks it to excerpt were never shown

## History
- 2026-11-17 b110: created from the swe-marathon repo study
