---
name: A git range secret scan silently scanned a different scope than it implied
kind: finding
attached_to:
  - {to: tool-output-states-its-limits, as: evidence+}
---
A secret scanner's range mode read only added lines, so a push touching a file that already held a secret passed; merge commits showed no diff, so conflict-resolution secrets went unscanned; its documented range example also scanned other branches.

## Sources
- notes/items/gh-gitleaks-gitleaks-issues-2218.md: issue #2218, PRs #2301 and #2285; confirmed in source, one reported case each

## History
- 2026-11-16 b36: created from gitleaks #2218
