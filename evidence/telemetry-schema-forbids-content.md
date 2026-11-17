---
name: Telemetry schema forbids prompt, reasoning and secret attributes
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Enforce telemetry privacy in the schema: reject attribute names matching reasoning or secret terms, forbid prompt, completion and tool argument or result attributes by default, and never count a span as gate evidence.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: schemas/AGILE_V_TELEMETRY_EVENT.schema.json and docs/agile-v-runtime/17_OPENTELEMETRY_CONTRACT.md; unmeasured

## History
- 2026-11-17 b87: created from the Agile V skills repo note
