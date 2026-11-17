---
name: Re-prompt until the required line appears, then parse by code
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
When a model's output lacks the required marker line, re-prompt it a bounded number of times (up to 5), then parse the block structurally with code, capping its size.

## Sources
- notes/items/gh-caoshiyi-eat.md: EAT harness re-prompts on a missing Role line; parse_team_config.py parses and caps the team

## History
- 2026-11-16 b53: created from EAT
