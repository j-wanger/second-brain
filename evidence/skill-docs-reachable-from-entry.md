---
name: Test that every shipped skill doc is linked from the entry file
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
A test builds the Markdown link graph of a skill's directory from its entry file and fails if any shipped reference doc is unreachable, since an agent can never be routed to a doc nothing links to.

## Sources
- sources/repos/QoderAI__better-harness.md: test/skills-docs/doc-link-graph.test.mjs; unmeasured

## History
- 2026-11-17 b103: created from the better-harness repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to check-agent-config-in-code (consolidation): deterministic test that the shipped skill setup is wired
