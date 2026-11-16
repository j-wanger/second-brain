---
name: A host never set its retry flag, so one-retry hooks looped
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
An agent CLI never set its "stop hook active" flag on retries, so after-agent hooks that used it to stop after one retry looped, up to a hidden cap of about 100 nested retries per prompt, each a model call.

## Sources
- notes/items/geminicli-com-docs-hooks-reference.md: issue #20426, fixed by a 10-line PR; MAX_TURNS is 100 and session turns default to unlimited; the official example hook never reads the flag

## History
- 2026-11-16 b13: created from the Gemini CLI hooks reference
