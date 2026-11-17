---
name: With the model fixed, the repair scaffold moved solve rate widely
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
On SWE-bench Verified with the backbone held fixed, GPT-4o solved 36.2% under one repair scaffold against 23.2% under another, and Claude 3.5 Sonnet 53.0% against 33.6%.

## Sources
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: T1, 500 instances, one run per configuration; hard tiers near zero for most agents

## History
- 2026-11-17 b86: created from the study's supplementary repo; quality changed with the harness while the model stayed the same
