---
name: Log the exact start context each agent received
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Send the exact rendered start context each agent received to telemetry, so operators can see and check what every agent began with.

## Sources
- notes/items/gh-gastownhall-gastown.md: Gas Town's prime output recorded to OpenTelemetry
- notes/items/gh-openclaw-openclaw.md: OpenClaw records per session which context files were injected (name, path, origin, missing) and raw versus injected sizes, viewable on demand

## History
- 2026-11-16 b31: created from Gas Town
- 2026-11-16 b31: Sources line from OpenClaw; statement unchanged
