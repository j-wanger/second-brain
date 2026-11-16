---
name: A headroom-closed index inflated low baselines past 100%
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
A headroom-closed index divides by starting headroom against hand-picked reference constants, so a low baseline inflates it, and values above 100% were reported.

## Sources
- notes/items/arxiv-org-abs-2611-02797.md: benchmark/hci.py, HCI_REFERENCES

## History
- 2026-11-16 b19: created from SelfImprove-Bench
