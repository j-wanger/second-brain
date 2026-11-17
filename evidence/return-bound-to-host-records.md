---
name: Bind a sub-agent's return to the host's own records and file hashes
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
  - {to: bind-check-to-hash, as: technique}
---
Build a sub-agent's return from the host's own tool records, never the worker's summary; hash touched files before and after, fail if a target changed after execution, and label the result integrity-checked, not a semantic pass.

## Sources
- notes/items/gh-jisuzzzz-haechi.md: tools/delegate-return.mjs; the author notes hashes prove binding, not behaviour

## History
- 2026-11-16 b45: created from the haechi study
