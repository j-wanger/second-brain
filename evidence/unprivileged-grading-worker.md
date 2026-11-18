---
name: Run the graded submission as an unprivileged worker apart from the judge
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
When grading runs the agent's submission, run it as a fresh unprivileged user that cannot read or write the tests or verifier logs, inherits no environment and has output capped; root-side code judges only its raw observations.

## Sources
- sources/repos/harbor-framework__harbor.md: packages/rewardkit/src/rewardkit/sandbox.py and RFC 0003; stdout capped at 16 MiB; most verifiers otherwise run the submission as root in the process that decides the reward

## History
- 2026-11-17 b130: created from the Harbor repo study
- 2026-11-18 b149: Sources line from the Terminal-Bench Karotte port repo study
- 2026-11-18 f-b149: verifier b149 (log 19956): the same project's unprivileged re-run of agent code is already held on harden-grader-against-agent-code from the Preference Model post about this port, and the line shows no fresh user, uninherited environment or capped output as the statement requires; preferencemodel__terminal-bench-4-karotte-port line removed; statement unchanged
