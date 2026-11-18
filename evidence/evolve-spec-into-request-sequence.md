---
name: Build a long-horizon task by replaying a spec's evolution as requests
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
To test drift over a long session, have a model playing the method's author write 10-20 design versions from vague to the final spec, and turn each transition into 1-3 self-contained coding requests that contain no code.

## Sources
- sources/repos/lunaryan__drift-benchmark.md: generation/generate/design_variants_gen.py and coding_requests_gen.py; the agent never sees the spec documents

## History
- 2026-11-18 b139: created from the drift-benchmark repo study
