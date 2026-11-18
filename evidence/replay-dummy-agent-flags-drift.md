---
name: A record-and-replay dummy agent flags tasks whose live site drifted
kind: technique
attached_to:
  - {to: pin-live-answers-in-time, as: technique}
---
Run, as a unit test, a dummy agent that replays a person's recorded motions on each live-website task. When the site's layout drifts, the replay fails and flags the task for updating.

## Sources
- sources/repos/uiuc-kang-lab__agentic-benchmarks.md: benchmarks/osworld/README.md proposes it beside caching pages; not built in the repo

## History
- 2026-11-18 b161: created from the agentic-benchmarks repo note
