---
name: Loosen tests tied to details of the reference fix
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Find tests tied to details of the reference patch, such as exact error messages, and loosen them, keeping only tests the reference passes, so valid alternative fixes are not rejected.

## Sources
- notes/items/arxiv-org-abs-2603-00520.md: SWE-ABS Stage I decoupling prompt

## History
- 2026-11-16 b13: created from SWE-ABS
