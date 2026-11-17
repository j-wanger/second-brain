---
name: Log every check run so checks earn their place by catches
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Append one line per check run: check name, milliseconds, exit code and a timed-out flag. Each check then earns its place by counted catches, not by its timings.

## Sources
- notes/items/gh-carlrannaberg-claudekit.md: proposed by the note; the toolkit itself logs name, duration and exit code but no catches (unmeasured)
- notes/items/gh-yujunzhou-tellonce.md: every run appends one JSON line with status (pass, block, disabled, streak_bypass), rule ids and latency in ms

## History
- 2026-11-16 b14: created from claudekit
- 2026-11-16 f-b47: Sources line from tellonce (verifier b47, log 7052: logged but never written)
