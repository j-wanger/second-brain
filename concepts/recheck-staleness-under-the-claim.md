---
name: Re-make a staleness check under the claim that acts on it
aliases: [check-then-act race, stale lock reclaim, double winners]
kind: principle
parent: null
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: bind-check-to-hash, type: overlaps, why: "shared: a check is void once the state it judged changes; differs: that one hashes the checked bytes, this one is concurrent processes acting on a judgment that a shared lock or file is stale"}
status: dropped
demoted_to: recheck-staleness-under-the-claim
---
When concurrent processes judge a shared lock or file stale and then act on it, re-make the judgment under the claim that acts. Claiming the path alone lets several processes win.

## Implementations
- notes/items/gh-vitest-dev-vitest-issues-11901.md: rename-aside claims a path, not the generation judged stale, so a peer can rename away a cache another process just rebuilt (inferred from the code)

## History
- 2026-11-17 f-b78: created (verifier b78, log 11905): b78's store_gap said no idea covers check-then-act races between concurrent processes over shared files, which makes the outcome new; rename-aside-reclaim-double-winners moved here from bind-check-to-hash
- 2026-11-18 c: demoted to technique recheck-staleness-under-the-claim on concurrent-agents-conflict-through-reads: 'Re-make the judgment under the claim that acts' is a generic lock mechanism from one test runner's issue, a specific guard against acting 'on what it read before another's write'.
