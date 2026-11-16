---
name: One CI host's system disk was far slower than its work disk
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
On hosted Windows CI runners, unpacking a toolchain took about 3 min C: to C: against 3 s D: to D:; one 10 s disk sample gave C: 219 I/O per s against D: 7,044, about 32 times slower.

## Sources
- notes/items/gh-actions-runner-images-issues-8755.md: GitHub runner-images issue 8755 and linked issues, 2023-2025; single samples; the image disables antivirus scanning on both drives, so the gap is the disk
- notes/items/gh-actions-runner-images-issues-8755.md: removing the fast drive slowed one project's Windows job from 1h10 to 1h25; a workspace moved to C: logged delays of 8-10 seconds every 30 seconds

## History
- 2026-11-16 b35: created from the runner-images C: drive issue
