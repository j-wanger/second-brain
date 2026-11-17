---
name: Skip a context file still equal to its shipped template
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When assembling the system prompt, skip any bootstrap file whose bytes equal the bundled template, so uncustomized defaults cost no tokens.

## Sources
- notes/items/gh-hkuds-nanobot.md: _is_template_content in context.py; unmeasured

## History
- 2026-11-16 b60: created from the nanobot repo study
