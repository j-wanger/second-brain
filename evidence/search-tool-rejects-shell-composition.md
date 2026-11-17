---
name: A search tool's allowlist rejects shell composition outright
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Expose shell search only through a fixed command allowlist whose parser rejects any separator, redirection or subshell, rather than trying to judge what a composed command does.

## Sources
- notes/items/arxiv-org-abs-2608-16742.md: TDD-Agent grep/find tool (appendix D); unmeasured

## History
- 2026-11-16 b52: created from TDD-Agent
