---
name: Denying the registry domain still leaked the answer through a shared CDN
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Denying the package registry's domain did not stop an agent sandbox fetching the answer: the registry shared CDN addresses with an allowed domain, and routing by TLS name still pulled the full 7 MB source package.

## Sources
- sources/repos/DeepCommit-ai__SWE-Milestone.md: docs/quarantine.md, confirmed empirically; one registry and one CDN

## History
- 2026-11-17 b91: created from the SWE-Milestone repository
