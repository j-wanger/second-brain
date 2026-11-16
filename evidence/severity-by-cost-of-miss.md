---
name: Fail a check only where a miss is costly; elsewhere print a message
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Grade each check's severity by the cost of a miss: fail only where it is costly (such as a migration or removed feature flag), otherwise post a message, and warn on a hand edit to a generated file.

## Sources
- notes/items/docs-gitlab-com-development-changelog.md: GitLab's Danger changelog plugin; a wrong key or category also fails

## History
- 2026-11-16 b35: created from GitLab's changelog docs
