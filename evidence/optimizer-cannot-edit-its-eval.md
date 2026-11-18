---
name: A host-owned hook keeps the optimizer from editing what scores it
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
A pre-tool hook owned by the framework, not by skill text the optimizer can rewrite, blocks edits to test split ids, test rollouts and answer keys; protected eval files are content-hashed and re-verified before any rollout is paid for.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: plugins/cap-evolve/hooks/deny_sealed_edits.py and core/cap_evolve/harness.py; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
