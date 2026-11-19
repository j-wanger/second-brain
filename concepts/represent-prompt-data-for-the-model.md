---
name: Shape prompt data for the model, not for the code
aliases: [symbol tuning, prompt data format, ID remapping]
kind: tradeoff
parent: null
theme: context-engineering
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
  - {hub: context-budget, role: also}
relations:
  - {to: tool-interface-is-context, type: overlaps, why: "shared: text the model reads is shaped for the model; differs: that one covers a tool's interface and how to tune it, this one any data or schema placed in the prompt"}
---
Data and schemas placed in a prompt are written for the model, not copied from the code: small integer IDs for UUIDs, plain words for types. Compact formats trade tokens against accuracy by model and data shape; measure both.

## Implementations
- sources/repos/BoundaryML__baml.md: the docs offer TOON or YAML for prompt data and say savings depend on how tabular the data is, while accuracy can differ by model (unmeasured)
- sources/repos/BoundaryML__baml.md: optional types render as "string or null", since some models misread "string | null" (unmeasured)
- sources/repos/BoundaryML__baml.md: symbol tuning aliases enum labels to k1, k2 so the model classifies from the descriptions, not its priors on the label words (unmeasured)
- sources/repos/parsaalian__autoe2e.md: AutoE2E strips every HTML attribute outside an allowlist before the element reaches the model, to cut tokens per element (unmeasured)

## History
- 2026-11-17 b90: created from the BAML repo; no idea covered how data and schemas in a prompt are represented for the model, only tool interfaces
- 2026-11-18 b148: Implementations line from the AutoE2E repo study; statement unchanged
