---
name: Label retried flakes known or new instead of failing the build
aliases: [known-flake list, flaky-new label]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Retry failing test files; a file that fails then passes is reported as a known flake if listed, or a new flake with higher priority if not. Failing the build on unlisted flakes was tried and reverted within four days.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's CI runner and the history of its strict mode, reverted because unlisted flakes failed builds on main and pull requests; one project
- notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md: an unknown failing test is rerun in the same build up to a count set per test type, stopping at the first flip, and logged as a new flake; 81% detection claimed without method
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: the runner script itself; strict mode for unlisted files (#41204) was reverted four days later
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: a 20-day query across main, stable branches, scheduled runs and other PRs marks a flake known; a known test never opens an alert

## History
- 2026-11-16 b8: created from Bun's flaky-tests list
- 2026-11-16 b34: Sources line from the Atlassian flakiness post
- 2026-11-16 b46: Sources line from Bun's runner script
- 2026-11-16 b65: Sources line from Camunda's flaky test gate
