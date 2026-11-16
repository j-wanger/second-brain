---
name: An extra verify stage over independent reviewers mostly recalibrated
aliases: [three-stage review panel count]
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A verify stage added after independent reviewers and synthesis rejected 2 of 150 findings and lowered 21 severities, so the extra pass mostly recalibrated severity rather than catching wrong findings.

## Sources
- notes/items/gh-umputun-revmux.md: revmux's finders, synthesis and verify panel; the project's own count, one run of counts

## History
- 2026-11-16 f-b8: created from revmux (verifier b8: a measured result logged as none)
