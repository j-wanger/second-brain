---
name: Compile prompt settings from a probed model profile by threshold rules
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
Probe a model's capabilities, then set prompt parts by threshold rules: few-shot benefit above 0.25 turns on at least 2 examples, below 0.08 turns them off; JSON reliability below 0.90 adds the schema and forbids extra fields.

## Sources
- sources/repos/lanshi17__APC.md: apc-pipeline/apc/compiler/rules.py, profile from 15 capability probes (unmeasured here; see rule-compiled-prompt-below-zero-shot)

## History
- 2026-11-18 b138: created from the APC repo study
