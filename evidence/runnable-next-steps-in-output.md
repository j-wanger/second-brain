---
name: "Put runnable, read-only next-step commands in every report"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Each JSON report carries next steps: read-only commands with no placeholders, filled from a real finding, that an agent can run verbatim, since agents act on the output in front of them rather than on reference docs.

## Sources
- sources/repos/fallow-rs__fallow.md: crates/types/src/output.rs; the telemetry basis is cited without numbers

## History
- 2026-11-17 b125: created from the fallow repo study
