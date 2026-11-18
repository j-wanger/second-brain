---
name: Return sandbox results as JSON, never pickle
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
---
Run generated code in a container with no network and fixed memory and CPU, and return its results to the host as JSON, never pickle, since unpickling data written beside untrusted code could run that code on the host.

## Sources
- sources/repos/besionisrael__assure-harness.md: inspect_eval/sandbox compose.yaml and entry.py (unmeasured)

## History
- 2026-11-17 b116: created from the assure-harness repo note
