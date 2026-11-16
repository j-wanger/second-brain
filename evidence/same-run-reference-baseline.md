---
name: Time a submission against a reference run on the same machine
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Replace an absolute wall-clock floor with a baseline measured in the same run: alternate reference and submission runs on one machine and cap the submission at twice the reference's mean.

## Sources
- notes/items/preferencemodel-com-blog-terminal-bench-4-is-saturated.md: Terminal Bench 4 port, run_against_reference; under the old 1,000 ms floor one run passed at 1,090 ms, partly by luck

## History
- 2026-11-16 b29: created from the Terminal Bench 4 audit post
