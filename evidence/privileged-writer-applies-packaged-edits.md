---
name: Untrusted code only packages its edits; a privileged writer applies them
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
The job running untrusted code holds no write access: it uploads its changed files as an artifact, and a separate service commits them, refusing edits under the CI config directory. The job checks that path too, for a clearer error.

## Sources
- sources/repos/autofix-ci__action.md: index.ts; a CI formatter action, not an agent; server-side enforcement is stated in a code comment, not seen; unmeasured
- sources/repos/microsoft__playwright.md: bots.md and publish-calls.ts; the agent job holds no write credentials, a fresh job applies its calls and refuses a patch touching .github/; the authors say the checks catch mistakes, not a hostile agent (unmeasured)

## History
- 2026-11-17 b115: created from the autofix.ci action repo study
- 2026-11-18 b142: Sources line from the Playwright repo study; statement unchanged
