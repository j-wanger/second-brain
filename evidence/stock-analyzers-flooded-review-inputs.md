---
name: Stock security analyzers fed a reviewer mostly false findings
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On a 50-PR logic-bug corpus, stock security rule packs gave 38 in-diff findings for 1 true positive and a secret scanner 11 findings, all false; an earlier pooled precision of 90.9% was an artifact.

## Sources
- sources/repos/kodustech__kodus-ai.md: scripts/security-benchmark/README.md; the corpus has no secrets or vulnerable dependencies, so recall is not scored

## History
- 2026-11-18 b136: created from the kodus-ai repo study
