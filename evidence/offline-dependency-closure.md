---
name: Bake only the dependency closure and cut every registry
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Bake only the third-party dependency closure into the image and cut all package registries; refuse to launch when a sandbox policy is missing; mask test files with chmod 000 and strip inline tests.

## Sources
- notes/items/arxiv-org-abs-2603-13428.md: SWE-Milestone harness/e2e/quarantine.py, container_setup.py, test_masking.py

## History
- 2026-11-16 b26: created from SWE-Milestone
