---
name: Flag config keys that collapse onto a known name
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Catch a misspelt hook event or config key by stripping case and separators and flagging a key only when it then matches a known name; unknown keys stay silent, so the check raises few false alarms.

## Sources
- notes/items/gh-redhat-community-ai-tools-harness-eval.md: hooks/event_name_near_miss.py and frontmatter/near_miss_key.py against a known-name list; unmeasured

## History
- 2026-11-16 b47: created from the harness-eval study
- 2026-11-16 f-b47: moved from guard-the-boundary-out-of-reach to the new idea check-agent-config-in-code (verifier b47)
