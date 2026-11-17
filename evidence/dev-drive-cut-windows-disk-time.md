---
name: A faster virtual disk cut Windows install and restore times
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
On hosted windows-2022, IOPS measured C: 4,262, D: 83,588 and a virtual disk about 125,000; a Dev Drive cut one toolchain install from about 1 min to 11 s and cache restore from 1.5 min to 12 s.

## Sources
- notes/items/gh-actions-runner-images-issues-7320.md: uv PR 3522 and an IOPS post followed from the thread; jobs 1.5-2 times faster, one unchanged; ReFS lacks 8.3 short names, which hides a bug class

## History
- 2026-11-16 b64: created from runner-images issue 7320
