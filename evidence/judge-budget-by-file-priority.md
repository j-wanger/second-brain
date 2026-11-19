---
name: Give the judge's byte budget to the files it needs first
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
When verifier output files exceed a judge's byte budget, fill it in a fixed priority order: reward, then results and metrics, then test output, then the rest, not in sorted order.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: scripts/audit_common.py; plain sorted order spent the 60 KB budget on anti-cheat and early test reports, so the files the judge's schema asks it to excerpt were never shown

## History
- 2026-11-17 b110: created from the swe-marathon repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): fills one judge call's byte budget by file priority
