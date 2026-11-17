---
name: A sandbox daemon kept the agent socket it captured at start
kind: finding
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: evidence+}
---
An agent in a container sandbox authenticated to a code host as its user's personal account; unsetting the agent socket variable did nothing until the sandbox daemon restarted, since the daemon captured the socket at start.

## Sources
- notes/items/news-ycombinator-com-item-id-50422628.md: one blogger's report and the sandbox's issue; the vendor later added a setting to turn forwarding off

## History
- 2026-11-16 b48: created from the HN SSH-agent forwarding thread
