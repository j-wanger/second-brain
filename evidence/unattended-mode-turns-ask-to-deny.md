---
name: Turn an unverified ask into a deny when no human will answer
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When a guard cannot finish inspecting a command it answers ask, but if the hook payload declares a permission mode where no human is guaranteed to answer, it denies, since an ask there may be waved through.

## Sources
- sources/repos/Dicklesworthstone__destructive_command_guard.md: src/hook.rs; the host documents deny in every mode but not ask

## History
- 2026-11-17 b91: created from the destructive_command_guard repository
