---
status: dropped
dropped_why: "verifier b76 (log 11707): fine-tuned versus untuned bases says nothing about mixing many sources versus one, and no idea covers fine-tuning agent models at all"
name: Fine-tuning on pooled agent trajectories lifted a base model sharply
kind: finding
attached_to:
  - {to: mix-agent-training-data, as: evidence+}
---
Fine-tuning a 32B coding model on about 1.26M trajectories unified from 13 datasets raised its SWE-bench Verified score with SWE-agent from 2.2% to 40.3%; the headline gain of about 20% is the mean over untuned base models.

## Sources
- notes/items/arxiv-org-abs-2510-24702.md: Section 5 and Table 1; compares fine-tuned with untuned bases, not mixed data with a single dataset

## History
- 2026-11-17 b76: created from the Agent Data Protocol paper
- 2026-11-17 f-b76: dropped (verifier b76, log 11707): evidence+ on mix-agent-training-data removed; the comparison is fine-tuned against untuned bases
