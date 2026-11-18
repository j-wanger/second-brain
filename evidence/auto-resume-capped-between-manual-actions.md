---
name: Auto-resume an agent on PR feedback, capped between manual actions
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When an agent's pull request gets a CI failure, a merge conflict or requested changes, the orchestrator resumes the agent automatically, at most 10 times between manual actions by default; past the cap the task waits for a person.

## Sources
- sources/repos/jonwiggins__optio.md: reconcile-repo.ts and docs/reconciliation.md, OPTIO_MAX_AUTO_RESUMES (unmeasured)

## History
- 2026-11-17 b134: created from the Optio repo study
