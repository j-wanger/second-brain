---
name: Cut a JSON array to a budget but keep its ends and its errors
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
When cutting a JSON array to K items, spend 0.3 of K on the start and 0.15 on the end, fill the rest by diverse sampling, and always keep error-keyword and anomalous items beyond K.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: smart_crusher config.rs and crushers.rs; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
