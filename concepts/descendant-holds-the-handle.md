---
name: A descendant process can outlive its parent and hold what the supervisor waits on
aliases: [held pipe handle, grandchild holds the pipe, stray descendant]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: liveness-misjudged, role: primary}
  - {hub: agent-changes-what-steers-it, role: also}
relations:
  - {to: retry-only-on-the-cause, type: supports, why: "a descendant still holding a handle is a cause a Sleep or longer retry window does not fix"}
  - {to: limits-outside-the-agent, type: overlaps, why: "shared: a supervisor outside the child bounds its waits; differs: that one is the agent's budget and stop switch, this one is a process the child left behind"}
---
A child's descendant can outlive it and keep holding its output pipe, folder or working directory. A supervisor waiting for end of file or a delete then stalls, so ask which descendant is still alive.

## Implementations
- notes/items/devblogs-microsoft-com-oldnewthing-20131018-00-p-2893.md: a pipe read returns end of file only after every write handle closes, so a sibling or grandchild holding a copy stalls a supervisor reading a child's output (unmeasured)
- notes/items/gh-nodejs-node-issues-64406.md: Node's subprocess.kill() reaches only the direct child, so a shell child or a build driver leaves grandchildren running; about 27 downstream pull requests, several from agent harnesses, cross-reference the request (unmeasured)

## History
- 2026-11-17 f-b77: created (verifier b77, log 11832): b77's store_gap said no idea covers descendants outliving a child and holding its pipes or folders, which makes the outcome new; Chen line moved here from limits-outside-the-agent
- 2026-11-17 b83: kill-each-descendant-group and test-owns-its-children (technique) attached from the Playwright child-process fixture study; statement unchanged
- 2026-11-17 b83: refined with Node issue 64406; group-leader-tree-kill (technique) attached; statement unchanged
- 2026-11-17 b83: child-watches-parent-death (technique) attached from execa termination docs; statement unchanged
- 2026-11-18 f-b135: primary hub moved to liveness-misjudged (verifier b135, log 18662, hub accepted); agent-changes-what-steers-it kept as also
