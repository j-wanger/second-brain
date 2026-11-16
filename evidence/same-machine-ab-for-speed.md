---
name: Compare speed variants back to back on one machine
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
To compare CI speed variants, run the suite once per variant inside one job on one machine, so runner-to-runner variance drops out of the comparison.

## Sources
- notes/items/ichard26-github-io-blog-2025-03-faster-pip-ci-on-windows-d-drive.md: pip PR 13129 ran the suite three times in one job: TEMP on D:, on a ReFS drive, then on C:

## History
- 2026-11-16 b39: created from the pip Windows CI post
