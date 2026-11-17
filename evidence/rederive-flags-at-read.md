---
name: Re-derive a stored flag from its source at every read
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Recompute a derived flag, such as whether a span was verified, from the source each time it is read instead of trusting the stored value.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: adopted because stored derived values disagreed twice; no wider measurement
- notes/items/radicle-xyz-guides-protocol.md: a land record counts only when its commit is an ancestor of main, checked by the reader; proposed, inferred
- notes/items/gh-git-bug-git-bug.md: git-bug derives an entity's id from its first operation's hash and the reader rejects a ref whose name does not match it (unmeasured)
- notes/items/gh-xpropel-pi-remote.md: busy state is re-derived from the idle check at every turn end and agent end, since one missed settle event would leave it stuck

## History
- 2026-11-16 b20: created from the token-waste paper
- 2026-11-16 b40: Sources line from Radicle's protocol guide
- 2026-11-17 b72: Sources line from git-bug
- 2026-11-17 b85: Sources line from Pi-Remote
