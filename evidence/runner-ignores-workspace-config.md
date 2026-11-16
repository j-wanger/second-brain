---
name: Copy tests in after the agent stops and run them isolated from its config
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Copy the hidden tests in only after the agent stops, and run the test runner from the tests folder with isolated interpreter flags and a pinned root, so a config file the agent planted in the workspace is ignored.

## Sources
- notes/items/gh-mishraashmit0025-lgtm-agent-eval-harness.md: verify.py runs python -I -m pytest -p no:cacheprovider with confcutdir and rootdir set to the tests; the note finds the private area still writable during the run (inferred)

## History
- 2026-11-16 b22: created from lgtm-agent-eval-harness
