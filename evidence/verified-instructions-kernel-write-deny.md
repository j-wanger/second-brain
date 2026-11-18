---
name: Make verified instruction files unwritable at the kernel
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Verify the agent's instruction and skill files by signature before launch, then add a kernel write-deny rule for each verified file, so the agent cannot rewrite its own instructions even inside a directory it may write.

## Sources
- sources/repos/nolabs-ai__nono.md: crates/nono-cli/src/instruction_deny.rs (unmeasured)

## History
- 2026-11-18 b144: created from the nono repo
