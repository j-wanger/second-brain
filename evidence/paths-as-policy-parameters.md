---
name: Pass paths into a sandbox policy as parameters, not policy text
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
When building a sandbox profile, pass writable roots and other paths as parameters, never pasted into the policy text, so a crafted path name cannot change the policy.

## Sources
- notes/items/gh-openai-codex.md: Seatbelt profiles take -DWRITABLE_ROOT_n=<path> parameters; unmeasured
- notes/items/gh-mattpocock-sandcastle.md: the Seatbelt profile builder passes all paths as -D params, never into profile text; unmeasured

## History
- 2026-11-16 b22: created from the Codex sandbox crates, with Sandcastle
