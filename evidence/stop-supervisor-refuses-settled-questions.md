---
name: A stop supervisor refuses stops that ask settled questions
kind: technique
attached_to:
  - {to: finish-unblocked-work-before-asking, as: technique}
---
A separate supervisor agent judges each attempted turn end against the operator's messages and the approved plan. It replies stop-ok or a directive to continue, and refuses a stop that only asks what the messages or plan already settle.

## Sources
- sources/repos/rladr-org__reviewer-agent.md: stop_supervisor.txt prompt; the supervisor may not authorize commits, pushes or spending the operator did not grant; unmeasured

## History
- 2026-11-18 b153: created from the reviewer-agent repo study
