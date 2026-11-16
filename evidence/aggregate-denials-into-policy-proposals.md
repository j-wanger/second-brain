---
name: Count boundary denials and turn them into proposed policy changes
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Deduplicate the proxy's denials by host, port and binary, keep counts, and turn the summaries into proposed policy changes for review, instead of asking per action.

## Sources
- notes/items/gh-nvidia-openshell.md: OpenShell's denial_aggregator.rs and policy advisor (RFC 0002); unmeasured

## History
- 2026-11-16 b22: created from OpenShell
