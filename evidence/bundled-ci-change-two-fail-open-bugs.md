---
name: One pull request bundling five CI changes produced two fail-open bugs
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
One pull request bundled five CI changes; within a day it produced two fail-open bugs, both in the new job-selection plumbing, not in the policy change it carried.

## Sources
- notes/items/gh-zed-industries-zed-pull-26551.md: single pull request and its follow-up fixes

## History
- 2026-11-16 b64: created from the Zed CI refactor pull request study
- 2026-11-17 f-b64: moved from small-shards-localize-failures to guard-fails-closed beside ci-router-bugs-all-under-tested (verifier b64, log 9966): one PR shows where its bugs were, not that bundling hid which part caused a failure; the two fail-open bugs are cases of a guard failing open
