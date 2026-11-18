---
name: "A model verifier must return a verdict for every deterministic candidate"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A deterministic tool produces candidates; a separate model verifier, told to use only the supplied candidate, trace and source windows, returns schema-bound verdicts kept out of the tool's output. The run fails if any candidate lacks a verdict.

## Sources
- sources/repos/fallow-rs__fallow.md: docs/security-agent-verification.md and crates/cli/src/security.rs, exit 2 on unverdicted candidates (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
