---
name: Replaying guards over recorded calls exposed over-refusal
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Replayed over 39,038 recorded Bash calls, a pipe guard would have refused 1,658; a second replay found a strict test-command grammar credited only 8 of 1,303 honest test calls.

## Sources
- notes/items/gh-primefoldtools-andon.md: the author's replays before shipping; the replay script is unpublished
- sources/repos/PrimeFoldTools__Andon.md: the README's figure of about 1 in 24 Bash calls refused, each a test run whose status would have been hidden; shipped off by default for that reason

## History
- 2026-11-16 b38: created from Andon
- 2026-11-17 b102: Sources line from the Andon repo study
