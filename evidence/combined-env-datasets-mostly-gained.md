---
name: Combining two training environment datasets gave small, mixed changes
kind: finding
attached_to:
  - {to: mix-agent-training-data, as: mixed}
---
Fine-tuning on two SWE environment datasets combined, against the better one alone on SWE-bench Verified, scored 68.0% vs 66.0%, 60.3% vs 59.8% and 65.5% vs 65.0%, and fell 61.4% vs 62.4%; runs not stated.

## Sources
- sources/repos/GAIR-NLP__OpenSWE.md: README table; Qwen2.5 base models, SFT only, runs not stated; OpenSWE alone beat SWE-rebench alone in every cell

## History
- 2026-11-17 b94: created from the OpenSWE repo note
- 2026-11-17 f-b94: attached also as evidence- and statement restated with all four cells (verifier b94, log 13826): two of the three gains are 0.5 points and the one drop is 1.0, runs not stated, so it limits the idea as much as it supports it
- 2026-11-18 x: attached both for and against mix-agent-training-data; now one mixed attachment (owner ruling: mixed type)
