---
name: Shrink older tool output by age once the window is half full
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Once the prompt passes 50% of the window, keep the newest four tool results whole and cut older ones to head and tail with caps shrinking by age; never touch task text or model replies, and keep the full record.

## Sources
- notes/items/arxiv-org-abs-2608-26218.md: halflife_context.py, caps from 4096 down to 256 chars; no summary model; not ablated, and it helped only under context pressure
- sources/repos/sydches__yuj.md: repo study of halflife_context.py; activation_ratio and age-band caps, omission marker says retrieval unverified

## History
- 2026-11-16 b54: created from Same Model, Different Harness
- 2026-11-18 b158: Sources line from the Yuj repo study; statement unchanged
