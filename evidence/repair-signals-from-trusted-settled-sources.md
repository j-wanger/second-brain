---
name: Take repair signals only from settled checks and trusted reviewers
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
A read-only watcher turns only completed failing checks and each trusted reviewer's latest review on the recorded head into repair signals; pending checks and comments from authors outside the owner, member and collaborator roles never trigger a repair.

## Sources
- notes/items/gh-owainlewis-machinist.md: internal/controlplane/github_followups.go signals(); read in code

## History
- 2026-11-16 b66: created from Machinist
