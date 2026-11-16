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

## History
- 2026-11-16 b8: created from revmux
