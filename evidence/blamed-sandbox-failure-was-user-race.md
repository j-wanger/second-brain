---
name: A failure blamed on the sandbox also failed natively
kind: finding
attached_to:
  - {to: baseline-before-blaming-a-component, as: evidence+}
---
A test thought to fail because of the sandbox failed 5 of 7 runs under native runc, which pointed to a race in a parallel build, not a sandbox bug.

## Sources
- sources/repos/google__gvisor.md: same Tencent post; a Gradle parallel-build race; single case

## History
- 2026-11-17 b129: created from the gVisor repo study
