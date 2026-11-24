---
name: In one dated run, per-call language servers worked for 27 of 28 profiles; cold Kotlin missed
kind: finding
attached_to:
  - {to: bound-helper-process-footprint, as: mixed}
---
In one dated pi-lsp run (Pi 0.82.0), servers started per tool call and stopped after: 19 of 28 profiles passed with default waits, 8 with custom grace; cold-project Kotlin missed even with 15, 25 and 35 s repolls.

## Sources
- sources/repos/narumiruna__pi-extensions.md: packages/pi-lsp/test/docker/README.md; Docker Desktop Linux x86_64, three erroneous and three clean projects per profile; no comparison against a kept-alive server

## History
- 2026-11-24 b182: created from the pi-extensions repo study, item 31
