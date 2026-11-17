---
name: An eval harness skipped a service in every run and still exited normally
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An eval harness skipped one of three services in every run as unreachable yet exited normally, so its launcher recorded each run as ok and a reported 35.0% covered only two services.

## Sources
- sources/repos/SohailTSM__Requirements-as-the-Oracle.md: decision log; fixed by polling the health check and failing any run with no evaluation file for a requested service; one harness, no rate

## History
- 2026-11-17 b105: created from the Requirements-as-the-Oracle repo study
