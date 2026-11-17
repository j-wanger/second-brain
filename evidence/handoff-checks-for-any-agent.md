---
name: Hold stop-time checks in the repository, for whichever agent worked
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Tie the checks run when an agent finishes (security scans, dependency advisories, tests, linter) to the repository's settings, not to one agent, so they run at the handoff for any agent; the agent fixes findings before the pull request completes.

## Sources
- notes/items/github-blog-changelog-2025-10-28-copilot-coding-agent-now-automatically-validate.md: GitHub's coding agent, later third-party agents too; no catch or fix rate, and nothing on unfixable findings; parallel runs cut validation time 20% (vendor report, no baseline); admins may switch a check off, the stated reason being run time
- notes/items/github-blog-changelog-2026-03-18-configure-copilot-coding-agents-validation-tool.md: on 2026-06-09 the security checks extended to third-party agents under the same repository settings

## History
- 2026-11-16 b15: created from GitHub's Copilot validation changelog
- 2026-11-16 f-b15: requester-cannot-approve detail moved off this Sources line to independent-verifier (verifier b15: it is an instance of the maker not judging its own work)
- 2026-11-16 f-b47: Sources line from the Copilot validation-tools changelog (verifier b47, log 7065: logged but never written)
