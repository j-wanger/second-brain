---
name: An allowlisted read-only shell command wrote a file
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
In a live test, a shell command on a read-only allowlist wrote a file through a redirect, so the reviewer was given a fixed-argument git tool with no shell instead of bash.

## Sources
- notes/items/gh-rladr-org-reviewer-agent.md: pi-extensions/git-read-only/DESIGN.md; one recorded case

## History
- 2026-11-16 b47: created from the reviewer-agent study
