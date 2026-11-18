---
name: "Check that every surface of a tool returns the same findings"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A property-based harness generates small projects and checks that the command line, the agent tool server and the in-process API return the same findings and verdicts, with tool environment variables stripped and no surface ever skipped.

## Sources
- sources/repos/fallow-rs__fallow.md: docs/development/drift-contract.md; a missing server binary fails the harness rather than skipping that surface (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
