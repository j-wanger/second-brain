---
name: Raw trajectory events were almost all streaming chunks
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
In one optimizer's trajectory query tool, a run held 103,479 events, 103,321 of them streaming chunks, so paging the raw events took about 1,035 pages; the planned view rebuilds the effective request context and step-tool pairs instead.

## Sources
- sources/repos/rsi-gear__gear.md: trajectory-reconstruction implementation plan; one run

## History
- 2026-11-18 b153: created from the Gear repo study
