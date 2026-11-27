---
name: "One tool compiles prompt settings from a probed model profile"
kind: technique
attached_to:
  - {to: scaffolding-expires-with-the-model, as: technique}
---
One tool probes a model's capabilities, then sets prompt parts by threshold rules: few-shot benefit above 0.25 turns on at least 2 examples, below 0.08 off; JSON reliability below 0.90 adds the schema and forbids extra fields.

## Sources
- sources/repos/lanshi17__APC.md: apc-pipeline/apc/compiler/rules.py, profile from 15 capability probes (unmeasured here; see rule-compiled-prompt-below-zero-shot)

## History
- 2026-11-18 b138: created from the APC repo study
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
