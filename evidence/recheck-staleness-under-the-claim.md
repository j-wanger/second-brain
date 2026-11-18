---
name: "Re-make a staleness check under the claim that acts on it"
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
When concurrent processes judge a shared lock or file stale and then act on it, re-make the judgment under the claim that acts. Claiming the path alone lets several processes win.

## Sources
- notes/items/gh-vitest-dev-vitest-issues-11901.md: rename-aside claims a path, not the generation judged stale, so a peer can rename away a cache another process just rebuilt (inferred from the code)

## History
- 2026-11-18 c: demoted from idea recheck-staleness-under-the-claim: 'Re-make the judgment under the claim that acts' is a generic lock mechanism from one test runner's issue, a specific guard against acting 'on what it read before another's write'.
