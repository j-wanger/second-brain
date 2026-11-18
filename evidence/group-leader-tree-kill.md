---
name: Spawn the child as a group leader so its tree dies with one signal
kind: technique
attached_to:
  - {to: descendant-holds-the-handle, as: technique}
---
To end a child with its descendants, spawn it as a process-group leader on POSIX and signal the group; on Windows run taskkill /T /F without a shell. A container is a simpler boundary: stopping it ends the whole tree.

## Sources
- notes/items/gh-nodejs-node-issues-64406.md: the issue's userland split (detached plus kill(-pid), taskkill /T /F) as the standard design; Node's kill() reaches one handle; a maintainer notes not every subtree has its own process group (unmeasured)
- notes/items/gh-sindresorhus-execa-blob-main-docs-termination-md.md: execa explains why signalling the group after the child exits stays safe on Unix (the group id is reserved while any member lives); walked single pids have no such guarantee
- sources/repos/SWE-agent__mini-swe-agent.md: a subprocess per action, its group killed on timeout
- sources/repos/SYSUSELab__RepoNorm.md: command_watchdog.py, new session per command, group killed on timeout
- sources/repos/sourcefrog__cargo-mutants.md: unix.rs; Ctrl-C is forwarded to the test group (unmeasured)

## History
- 2026-11-17 b83: created from Node issue 64406 (cross-platform killTree)
- 2026-11-17 b83: Sources line added from execa termination docs
- 2026-11-17 b104: Sources line from the mini-swe-agent repo study
- 2026-11-17 b104: Sources line from the RepoNorm repo study
- 2026-11-18 b157: Sources line from the cargo-mutants repo study; statement unchanged
