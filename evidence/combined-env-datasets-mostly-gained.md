---
name: Combining two training environment datasets gained in three of four cells
kind: finding
attached_to:
  - {to: mix-agent-training-data, as: evidence+}
---
Fine-tuning on two SWE environment datasets combined beat either alone in three of four model and scaffold cells on SWE-bench Verified (68.0% at 72B); with one scaffold at 32B it fell, 61.4% against 62.4%.

## Sources
- sources/repos/GAIR-NLP__OpenSWE.md: README table; Qwen2.5 base models, SFT only, runs not stated; OpenSWE alone beat SWE-rebench alone in every cell

## History
- 2026-11-17 b94: created from the OpenSWE repo note
