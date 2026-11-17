---
name: Context management's gain shrank as the window grew
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
On SWE-Bench Verified, managed context beat no management by 35.7 points at a 32k window and 2.7 at 128k; nearly all the gain came from avoiding overflow (78.7% of unmanaged runs at 32k, 8.7% at 128k).

## Sources
- notes/items/arxiv-org-abs-2609-20804.md: harness-component ablation, four models, one run per setting

## History
- 2026-11-16 b59: created from the harness design study
