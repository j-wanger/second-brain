---
name: Edit-tool failures came from output format, fixed by tolerant parsing
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Edit-tool failures came from the format models wrote, not from matching: a patch tool failed 3 of 11 calls on decorated headers and a sketch tool 18 of 36 on marker-less sketches; tolerant parsing removed both.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/editbench/README.md; one 8-file toy task, one model, 3 runs per configuration

## History
- 2026-11-18 b151: created from the Ouroboros repo study
