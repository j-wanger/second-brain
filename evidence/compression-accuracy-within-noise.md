---
name: Compression left benchmark accuracy within noise at N=100
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
At N=100 per benchmark with gpt-4o-mini, compression left GSM8K at 0.870 against 0.870 and TruthfulQA at 0.560 against 0.530, inside the interval; SQuAD v2 kept 97% at 19% compression, BFCL 97% at 32%.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: README and headroom/evals; BFCL scored by a model judge; the authors read the TruthfulQA delta as no difference

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-17 f-b130: name drops 'Tool-output' (verifier b130, log 17992): GSM8K and TruthfulQA are math and factual QA prompts, not tool output
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
