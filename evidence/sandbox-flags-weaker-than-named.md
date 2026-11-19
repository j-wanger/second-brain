---
name: Agent sandbox flags held less than their names said
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: mixed}
---
Tested by effect, a CLI's read-only sandbox refused writes and network but allowed every read (/etc/hosts, ~/.ssh); no key excluded the global instruction file, which steered the reviewer; once, shell commands ran with no event in the stream.

## Sources
- sources/repos/openqodex__openqodex.md: docs/internal-reviewer-drivers.md; a handful of runs on one CLI version and one machine; the missing events were seen in one run only

## History
- 2026-11-18 b147: created from the OpenQodex repo study
- 2026-11-18 f-assess: also evidence- on check-a-setting-by-its-effect (assessment item 6): a check by effect that reads the agent's event stream missed shell commands in one run, so the observed behaviour can be incomplete
- 2026-11-18 x: attached both for and against check-a-setting-by-its-effect; now one mixed attachment (owner ruling: mixed type)
