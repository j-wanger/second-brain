---
name: Log every check run so checks earn their place by catches
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Append one line per check run: check name, milliseconds, exit code and a timed-out flag. Each check then earns its place by counted catches, not by its timings.

## Sources
- notes/items/gh-carlrannaberg-claudekit.md: proposed by the note; the toolkit itself logs name, duration and exit code but no catches (unmeasured)

## History
- 2026-11-16 b14: created from claudekit
