---
name: Unpack the dependencies' source into the workspace for the agent to grep
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
A build task downloads the source jars of every transitive dependency and unpacks them into one directory, so people and agents can grep the exact library source the project compiles against.

## Sources
- sources/repos/com-lihaoyi__mill.md: the resolvedMvnSources task, added for browsing by humans and LLMs (unmeasured)

## History
- 2026-11-17 b119: created from the Mill repo study
