---
name: Run the graded submission as an unprivileged worker apart from the judge
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
When grading runs the agent's submission, run it as a fresh unprivileged user that cannot read or write the tests or verifier logs, inherits no environment and has output capped; root-side code judges only its raw observations.

## Sources
- sources/repos/harbor-framework__harbor.md: packages/rewardkit/src/rewardkit/sandbox.py and RFC 0003; stdout capped at 16 MiB; most verifiers otherwise run the submission as root in the process that decides the reward
- sources/repos/preferencemodel__terminal-bench-4-karotte-port.md: before grading, every process of the agent's user is killed, and agent code is re-run demoted to that user in its own session, killed by process group on timeout

## History
- 2026-11-17 b130: created from the Harbor repo study
- 2026-11-18 b149: Sources line from the Terminal-Bench Karotte port repo study
