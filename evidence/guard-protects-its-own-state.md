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
- sources/repos/eqtylab__cupcake.md: builtins block any agent access to the policy directory and direct execution of the enforcement binary
- sources/repos/kenryu42__cc-safety-net.md: any mutation of the user or project policy path is a hard stop; SECURITY.md calls it a minimal exact-path guard, not an operating-system boundary

## History
- 2026-11-16 b45: created from the failproofai study
- 2026-11-17 b93: Sources line added from the failproofai repo study
- 2026-11-17 b123: Sources line from the cupcake repo study
- 2026-11-18 b135: Sources line from the cc-safety-net repo study; statement unchanged
