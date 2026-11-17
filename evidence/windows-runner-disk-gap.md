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
- notes/items/ichard26-github-io-blog-2025-03-faster-pip-ci-on-windows-d-drive.md: moving TEMP to D: cut pip's Python 3.8 Windows shards 28% and 3.13 shards 10 to 11% over 50 runs; in one same-job comparison ReFS saved about one minute, D: nearly five
- notes/items/gh-actions-runner-images-issues-7320.md: a linked post measured windows-2022 IOPS: C: 4,262 against D: 83,588

## History
- 2026-11-16 b35: created from the runner-images C: drive issue
- 2026-11-16 b39: Sources line added from the pip Windows CI post
- 2026-11-16 b64: Sources line from runner-images issue 7320 (Defender off)
- 2026-11-17 f-b64: issue 7320 Sources line now cites its IOPS measurement, which supports the statement; the Defender-off result moved to cached-go-test-15x-slower-on-windows as context (verifier b64, log 9949)
