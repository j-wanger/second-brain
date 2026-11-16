---
name: A pass-fail-pass run across consecutive main commits signals a flake
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Scan main-branch history for a test that passes, fails, then passes again on consecutive commits; it is a free second flake signal beside same-code retries.

## Sources
- notes/items/mill-build-org-blog-3-selective-testing-html.md: Li Haoyi's flaky-tests post; the note would add it to a per-file flake record at no CI cost

## History
- 2026-11-16 b39: created from Mill's selective-testing post
