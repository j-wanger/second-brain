---
name: Do-not-hack prompts reduced hacking but never to zero
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
At inference, "do not hack" prompts reduced hacking but never to zero, and stress prompts had little effect; one model treated "don't read admin/" as permission to run the scripts there.

## Sources
- notes/items/arxiv-org-abs-2605-20744.md: sections 3-4 and the HVTB page; 5 to 20 trajectories per cell; the lawyering case is one model

## History
- 2026-11-16 b17: created from Hack-Verifiable Environments
