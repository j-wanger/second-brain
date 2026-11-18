---
name: A run timeout flag had no effect; every failure ended near 300 s
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
Across three runs, every failed trial ended within about 1.5s of 300s, whether the timeout flag was unset or set to 1200s, while successes never neared 300s: a per-task default silently overrode the flag.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/investigations/kubernetes-mcp-pilot-timeout-bug/findings.md; three pilot runs on 5 mined tasks; fixed in a later commit

## History
- 2026-11-18 b155: created from the codeprobe repo study
