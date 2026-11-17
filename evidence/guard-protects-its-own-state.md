---
name: A guard denies the agent pausing, removing or editing it
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
An always-on policy denies the agent pausing or uninstalling the guard tool, or writing the guard's own state.

## Sources
- notes/items/gh-failproofai-failproofai.md: built-in self-protection policy
- sources/repos/FailproofAI__failproofai.md: builtin-policies.ts denies Write, Edit and NotebookEdit to the guard's state path, telling the agent to raise a blocking policy with the operator instead

## History
- 2026-11-16 b45: created from the failproofai study
- 2026-11-17 b93: Sources line added from the failproofai repo study
