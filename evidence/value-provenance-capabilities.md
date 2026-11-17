---
name: Tag every value with its sources and readers, and propagate them through data and control flow
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Each value carries its sources and allowed readers; a derived value takes the union of sources and intersection of readers over its dependencies, is trusted only if every source is, and inside a branch inherits the condition's dependencies.

## Sources
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL capabilities and STRICT mode; tags at the tool boundary are hand-written per data type

## History
- 2026-11-17 b72: created from CaMeL
