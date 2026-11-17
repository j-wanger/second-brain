---
name: One pull request bundling five CI changes produced two fail-open bugs
kind: finding
attached_to:
  - {to: small-shards-localize-failures, as: evidence+}
---
One pull request bundled five CI changes; within a day it produced two fail-open bugs, both in the new job-selection plumbing, not in the policy change it carried.

## Sources
- notes/items/gh-zed-industries-zed-pull-26551.md: single pull request and its follow-up fixes

## History
- 2026-11-16 b64: created from the Zed CI refactor pull request study
