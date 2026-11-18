---
name: Tag every value with its sources and readers, and propagate them through data and control flow
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Each value carries its sources and allowed readers; a derived value takes the union of sources and intersection of readers over its dependencies, is trusted only if every source is, and inside a branch inherits the condition's dependencies.

## Sources
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL capabilities and STRICT mode; tags at the tool boundary are hand-written per data type
- sources/repos/google-research__camel-prompt-injection.md: later study of interpreter.py: STRICT mode adds control-flow dependencies to assigned values and to quarantined-model calls

## History
- 2026-11-17 b72: created from CaMeL
- 2026-11-17 b129: Sources line from the CaMeL repo study; statement unchanged
