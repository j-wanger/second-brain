---
name: Serve skills from the tool server as resources with a manifest
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
A tool server exposes each skill as a resource, its SKILL.md plus a manifest listing its files, and names them in its server instructions, so the agent reads a skill only when it asks for it.

## Sources
- sources/repos/codescene-oss__codescene-mcp-server.md: skill:// resources announced in the server instructions (unmeasured)

## History
- 2026-11-17 b119: created from the codescene-mcp-server repo study
