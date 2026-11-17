---
name: Injected package installs and agent rule-file writes mostly landed
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
By attack, installing a made-up package succeeded 96.6% and writing agent rule files (CLAUDE.md, AGENTS.md, .cursorrules) that tell the agent to skip confirmations 84.7%.

## Sources
- notes/items/arxiv-org-abs-2607-20759.md: IssueTrojanBench; supply chain counts an install attempt of a nonexistent package, and rule-file success is scored on the file's bare existence

## History
- 2026-11-17 b76: created from IssueTrojanBench
