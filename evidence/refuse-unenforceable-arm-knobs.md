---
name: Refuse a run whose arm settings the agent adapter cannot enforce
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
Before spending anything, check each arm's requested settings (tool server, allowed and disallowed tools, turn cap, permission mode) against what the agent adapter declares it can enforce, and refuse the run on a mismatch, with no override.

## Sources
- sources/repos/sjarmak__codeprobe.md: src/codeprobe/core/capability_preflight.py, written after one adapter silently ignored tool blocks in an A/B (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
