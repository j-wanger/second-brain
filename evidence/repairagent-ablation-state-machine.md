---
name: Without its phase machine a repair agent fixed fewer bugs at higher cost
kind: finding
attached_to:
  - {to: consolidate-tools-by-task, as: evidence+}
---
On 100 bugs, a repair agent made 21 correct fixes at $16; without its phase state machine 14 at $31, and without search tools 11 at $28.

## Sources
- notes/items/arxiv-org-abs-2403-17134.md: Section V ablation; one run per configuration, no significance test, no repeats, GPT-3.5; it fixed 164 of 835 Defects4J bugs overall

## History
- 2026-11-16 b58: created from RepairAgent (ICSE 2025)
