---
name: A pre-push hook refuses refs other than branches and tags
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
In a pre-push hook, read every ref being pushed and refuse any outside refs/heads/ and refs/tags/, so side refs such as notes holding emails and transcript paths cannot reach the remote.

## Sources
- notes/items/agent-trace-dev.md: proposed after git-ai pushes refs/notes/ai on every push with authors as name and email; a range leak scan does not read notes refs (unmeasured)

## History
- 2026-11-17 b83: created from the Agent Trace spec study
