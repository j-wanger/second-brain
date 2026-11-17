---
name: A stop gate using the wrong exit code probably never blocked
kind: finding
attached_to:
  - {to: check-agent-config-in-code, as: evidence+}
---
Read in code, a stop-time validator signalled failure by printing result block and exiting 1, which the host's contract does not treat as blocking, so the gate looked real but probably never blocked.

## Sources
- notes/items/gh-disler-claude-code-hooks-mastery.md: validators/validate_file_contains.py against the hook contract the repo's README quotes; not run

## History
- 2026-11-17 b73: created from the hooks-mastery repo study
- 2026-11-17 f-b73: verifier b73 (log 11219): guard-fails-closed attachment removed; the gate computes its verdict and signals it wrongly, not a guard that cannot read its input; statement unchanged
