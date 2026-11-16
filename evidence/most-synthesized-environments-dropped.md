---
name: "Most environments synthesized from PRs did not survive filtering"
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
From about 572k pull requests, a synthesis pipeline built 45,320 Docker environments and kept about 9,000 to 10,000 for training: most built environments were filtered out.

## Sources
- notes/items/gh-gair-nlp-openswe.md: OpenSWE / daVinci-Env intent section

## History
- 2026-11-16 b28: created, from OpenSWE
