---
name: A harness tuned for one model lost under another
aliases: [no transfer of harness tuning]
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
A hand-engineered harness that beat the original seed under one model lost to that seed under gpt-oss-120b.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: textbook-baselines study; contrasts with harness-gains-transfer-across-models
- notes/items/doi-org-10-5281-zenodo-23720889.md: preprint §8 and Appendix F

## History
- 2026-11-16 b6: created from the textbook-baselines study
- 2026-11-16 f6: unsupported rule removed from statement (verifier b6)
- 2026-11-16 b7: Sources line from the textbook-baselines preprint; statement unchanged
