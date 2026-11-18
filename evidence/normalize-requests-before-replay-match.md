---
name: Strip nondeterministic text before matching a recorded request
kind: technique
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: technique}
---
When tests replay recorded model traffic keyed by a hash of the request, strip nondeterministic fields first (ids, timestamps, versions, generated agent text), or replay never matches. Editing a prompt orphans its recording.

## Sources
- sources/repos/DataDog__dd-trace-js.md: VCR proxy with regex and JSON body normalizers; cassette names are provider, path, method and request hash
- sources/repos/githubnext__testpilot.md: TestPilot keys replayed completions on prompt and temperature and replaces the temp test directory in error messages, since feedback prompts embed machine-specific failure text

## History
- 2026-11-17 b91: created from dd-trace-js
- 2026-11-17 b128: Sources line from the TestPilot repo study
