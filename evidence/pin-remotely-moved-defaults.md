---
name: Pin agent defaults the vendor can move remotely
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Pin harness defaults that a vendor can change by remote feature flag without a release, such as the maximum subagent spawn depth, so the harness does not change under the same version.

## Sources
- notes/items/gh-trailofbits-claude-code-config.md: env pins CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=3; the remote-flag claim comes from the authors' reading of the binary, not verified by the note
- sources/repos/trailofbits__claude-code-config.md: settings.json pins the spawn depth at 3, today's default, since the default comes from a remote flag seen in the binary

## History
- 2026-11-17 b73: created from the Trail of Bits Claude Code config study
- 2026-11-18 b160: Sources line from the trailofbits claude-code-config repo study; statement unchanged
