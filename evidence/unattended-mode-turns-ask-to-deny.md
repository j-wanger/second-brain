---
name: Turn an unverified ask into a deny when no human will answer
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When a guard cannot finish inspecting a command it answers ask, but if the hook payload declares a permission mode where no human is guaranteed to answer, it denies, since an ask there may be waved through.

## Sources
- sources/repos/Dicklesworthstone__destructive_command_guard.md: src/hook.rs; the host documents deny in every mode but not ask
- sources/repos/kenryu42__cc-safety-net.md: standard mode asks only in permission modes where the prompt reaches a person; hosts whose ask fails open or may be answered automatically keep the deny

## History
- 2026-11-17 b91: created from the destructive_command_guard repository
- 2026-11-18 b135: Sources line from the cc-safety-net repo study; statement unchanged
