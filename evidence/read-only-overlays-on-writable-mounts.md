---
name: Lay read-only mounts over what steers or runs on the host
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
When an agent's workspace or repository is mounted writable, lay read-only mounts over the files inside it that the host later executes or that steer the agent (git config, hooks, agent config, plugin code), so the agent cannot plant them.

## Sources
- notes/items/gh-mattpocock-sandcastle.md: protectGitMounts re-mounts .git config, hooks, info and the worktree pointer read-only so the agent cannot plant a hook the host later runs; unmeasured
- notes/items/gh-nanocoai-nanoclaw.md: nested read-only mounts over the agent folder for its container config, composed context file and stamped plugin code; enforced for the code the agent executes; unmeasured
- notes/items/gh-openai-codex.md: bubblewrap binds / read-only, binds each writable root, then re-binds .git, the resolved gitdir and .codex read-only; symlinked or missing protected paths get /dev/null mounted
- notes/items/gh-trailofbits-claude-code-devcontainer.md: .devcontainer/, .git/config and .git/hooks/ bind-mounted read-only over the writable workspace so the agent cannot plant a hook or mount that later runs on the host; unmeasured

## History
- 2026-11-16 b22: created from Sandcastle (as read-only-git-control-mounts); widened and renamed in the same batch with a personal chat-agent repo's mounts
- 2026-11-16 b22: Sources line from the Codex sandbox crates
- 2026-11-16 b24: gained a Sources line from Trail of Bits' devcontainer
