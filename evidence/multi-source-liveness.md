---
name: Judge a subprocess alive from several signals
aliases: [watchdog, silence is not death]
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Reset an idle timer (2m) on any of stdout, stderr or a growing session file, and cap each attempt with a hard timeout (20m). Without partial-message streaming, an idle watchdog killed synthesis twice at 120s.

## Sources
- notes/items/gh-umputun-revmux.md: revmux's process supervisor; the kills were measured by its authors
- notes/items/gh-anthropics-claude-code-issues-75036.md: asks to judge liveness by stream deltas or child-process activity and bound retries by progress; proposes summing CPU over the whole process tree, not one pid, in place of per-launch timeout knobs (inferred)

## History
- 2026-11-16 b8: created from revmux
- 2026-11-16 b20: Sources line from the agent stall-watchdog issue
- 2026-11-16 f-b20: stall-timeout count removed from the agent stall-watchdog Sources line (verifier b20, log 2467: a longer single timeout says nothing about judging liveness from several signals)
