---
name: Hold the child's handle, not its recorded process ID
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
A runner that kills children keeps a handle or child object and checks its exit status before signalling; a process ID plus creation time is used only when identity must cross process boundaries.

## Sources
- notes/items/devblogs-microsoft-com-oldnewthing-20110107-00-p-11803.md: Chen: the kernel keeps a process object, and its ID, until the last handle closes; Node's ChildProcess and exitCode serve as the handle

## History
- 2026-11-17 b77: created from Raymond Chen's post on process ID reuse
