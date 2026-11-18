---
name: Two percent of cold-cache calls carried a third of a side query's cost
kind: finding
attached_to:
  - {to: report-the-tail-beside-the-median, as: evidence+}
---
About 98 % of a transcript-replaying side query's calls re-read the transcript from prompt cache; the ~2 % that hit a cold cache carried over a third of its cost.

## Sources
- sources/repos/gist__flamerix.md: the authors' telemetry on the agent_summary side query

## History
- 2026-11-17 b128: created from the repo study of the agent_summary gist
