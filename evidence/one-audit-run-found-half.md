---
name: One security-audit run found about half of what repeated runs found
kind: finding
attached_to:
  - {to: rerun-one-checker-and-merge, as: evidence+}
---
In the authors' test runs of a multi-agent security-audit skill, a single run found roughly half of the vulnerabilities that repeated runs on the same repository found in total.

## Sources
- sources/repos/cloudflare__security-audit-skill.md: authors' report; no run counts or repositories given

## History
- 2026-11-17 f-b119: created from the security-audit-skill Implementations line on rerun-one-checker-and-merge (verifier b119, log 16672): an observed result is a finding
