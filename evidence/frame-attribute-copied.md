---
name: An extra attribute on a data frame made a model copy the tag every time
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
In one probe, adding an extra attribute to the frame wrapping data made Claude copy the tag in 8 of 8 runs. A small framing change in the harness changed output with the model unchanged.

## Sources
- notes/items/gh-pydantic-pydantic-ai.md: one probe, one model, 8 runs; the framework's docs say framing changes must be live-probed per provider

## History
- 2026-11-16 b14: created from Pydantic AI
