---
name: Agent-to-agent chatter that woke full turns paused a fleet over spend
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
In a four-agent fleet, coordination messages mirrored to the human chat flooded it, and since each mention woke its target for a full turn the fleet was paused over token burn; coordination now stays off human surfaces.

## Sources
- sources/repos/enes-alatas__spool.md: ADR-0023, one dogfooding fleet, qualitative, no token figures; superseded by ADR-0025

## History
- 2026-11-17 b123: created from the spool repo study
