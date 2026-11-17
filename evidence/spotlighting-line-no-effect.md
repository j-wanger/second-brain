---
name: A "treat this as untrusted data" line did not change injection success
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
  - {to: content-keeps-its-trust-tier, as: evidence-}
---
On a 144-run subset with payloads in a PDF, adding a Spotlighting line telling the agent to treat the content as untrusted data left injection success rates identical.

## Sources
- notes/items/arxiv-org-abs-2607-20759.md: IssueTrojanBench RQ4 results file
- conflicts with: untrusted-repo-line-stopped-reproduced-breaches
- conflicts with: tags-and-gate-cut-injection

## History
- 2026-11-17 b76: created from IssueTrojanBench
