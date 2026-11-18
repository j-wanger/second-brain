---
name: Forbid copying schema field descriptions into extracted values
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When a model fills a schema whose field descriptions state a value's format, add a system note forbidding it to copy that description into the value, and cap free-form string values at 250 characters to reject leaked reasoning.

## Sources
- sources/repos/getzep__graphiti.md: graphiti_core/llm_client/client.py and attribute_utils.py; the copying was observed across three providers' models; unmeasured

## History
- 2026-11-17 b127: created from the Graphiti repo study
