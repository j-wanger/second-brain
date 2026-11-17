---
name: Journal each consumed signal so a restart never repeats a repair
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Record the ID of every feedback signal a repair consumed in a replayable event journal, so a restarted controller rebuilds its state and never repeats a repair already made.

## Sources
- notes/items/gh-owainlewis-machinist.md: github_factory_state.go GitHubHandled; a test pins it

## History
- 2026-11-16 b66: created from Machinist
