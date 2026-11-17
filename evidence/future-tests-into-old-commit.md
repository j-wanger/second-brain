---
name: Build a long-horizon task from an old commit and a later commit's tests
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
Pair an old commit with a later one, copy the later commit's tests into the old code, and define the task gap as the tests passing on the later code but not the current one.

## Sources
- notes/items/gh-skylenage-ai-swe-ci.md: initialize.py and tools.py generate_nonpassed_dir; 100 Python repos

## History
- 2026-11-16 b53: created from the SWE-CI repo
