---
name: Add dynamic-use edges before calling code dead
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Find dead code on a static symbol graph augmented with edges for dynamic use (production endpoint logs, script invocations, URL routes, job dispatch names), and mark as dead only nodes unreachable from live roots, cycles included.

## Sources
- notes/items/engineering-fb-com-2023-10-24-developer-tools-automating-dead-code-cleanup.md: Meta's SCARF over one graph spanning five languages; some edges, such as a route with zero traffic, do not keep a target alive

## History
- 2026-11-16 b35: created from Meta's SCARF post
