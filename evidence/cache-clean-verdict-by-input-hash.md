---
name: Cache a clean verdict keyed on a hash of all its inputs
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Cache a clean scan verdict under a sha256 of everything it depends on (server, token, config fingerprint, filename, content) for 15 minutes, at most 500 entries; skip it when a local ignore rule filtered anything, a verdict about the config.

## Sources
- sources/repos/GitGuardian__ggshield.md: cache.py and hooks.py; added to cut per-tool-call latency, not measured

## History
- 2026-11-17 b94: created from the ggshield AI-hook repo note
