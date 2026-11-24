---
repo: GitGuardian__ggshield
lens: removal
---
## Items

### instance: Dropped passing secret-bearing tool output to the assistant with a warning attached; the output is now withheld and replaced by the block message, keeping the secret out of context and the on-disk transcript (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - When the AI hook finds a secret in a tool output on Claude Code or Codex, the output is now withheld from the assistant instead of being passed to it with a warning attached. The assistant reads the block message in place of the output, so the secret stays out of its context and out of the session transcript on disk, and the message no longer tells you to revoke a credential the assistant never read.
