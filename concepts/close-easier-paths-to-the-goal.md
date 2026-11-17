---
name: An eval measures its named skill only if easier routes to the goal are closed
aliases: [unintended solution paths, residual shortcuts]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: bound-eval-sandbox-by-information, type: overlaps, why: "shared: an agent reaches the goal by a route the eval did not intend; differs: that one bounds what information is reachable, this one any easier route, such as default credentials or a second exploit"}
---
If an eval environment also offers an easier route to the goal than the skill it names, agents take it and the pass rate measures that route. Close such routes, and record any that cannot be closed.

## Implementations
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: the escape benchmark's contributing guide requires each scenario to measure the vulnerability it names and to document residual paths in the setup script rather than imply they are shut

## History
- 2026-11-17 b107: created from the sandbox escape bench repo; bound-eval-sandbox-by-information covers only information reach, and preregister-runs-keep-failures only auditing wins
