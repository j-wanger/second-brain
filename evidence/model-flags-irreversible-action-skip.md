---
name: A cheap model flags irreversible actions; the explorer skips them
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before an exploring agent executes a browser action, a cheap model classifies the target element as critical (irreversible, such as deleting an account or purchasing); critical actions are skipped but still read for information.

## Sources
- sources/repos/parsaalian__autoe2e.md: AutoE2E prompts.py and infer_utils.py; the classifier is a model, not a rule, and its misses are unmeasured

## History
- 2026-11-18 b148: created from the AutoE2E repo study
