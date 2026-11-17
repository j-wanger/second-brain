---
name: "Diff installed hook config against the expected one"
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Compare the installed hook or tool configuration against the expected one and report added, modified and removed entries; record the hook script's sha256 before and after copying it.

## Sources
- notes/items/gh-snyk-agent-scan.md: guard.py _compute_hooks_diff and _copy_hook_script; not run

## History
- 2026-11-16 b69: created from Snyk Agent Scan
