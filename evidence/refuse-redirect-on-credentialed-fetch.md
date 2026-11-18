---
name: Refuse redirects when fetching with project credentials
status: dropped
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
When the harness fetches hosted agent skills with project credentials, refuse redirects so the credentials never reach another host; on a 5-second timeout or any failure, fall back to the bundled skills.

## Sources
- sources/repos/langfuse__langfuse.md: worker/src/features/in-app-agent/runtime/skills.ts, hosted skill names override bundled ones (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study; attached for the credential rule, the overlay and fallback alone are plain engineering
- 2026-11-18 f-b138: dropped (verifier b138, log 18842): refusing redirects on the harness's own credentialed fetch never touches the agent's context, so it does not carry out keep-private-values-out-of-context; no held idea covers where harness credentials may travel
