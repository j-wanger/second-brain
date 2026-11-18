---
name: The person running an agent authors its commits
aliases: [agent as co-author, commit accountability]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
Record the person who runs a coding agent as the author of its commits, responsible for the change, and credit the agent only as co-author. Use a real identity, not a sandbox placeholder.

## Implementations
- sources/repos/datalad__datalad.md: CONTRIBUTING.md forbids an assistant as commit author and placeholder sandbox emails, which squatter accounts can claim (unmeasured)
- sources/repos/gastownhall__beads.md: agent commits carry a runtime-model-reasoning signature on behalf of the user, with unknown-model as a placeholder rather than a guessed model name (unmeasured)
- sources/repos/itsallcode__openfasttrace.md: the contribution policy accepts AI-assisted code but refuses pull requests submitted directly by agents; a real person must be responsible (unmeasured)

## History
- 2026-11-17 b121: created from the DataLad repo study
- 2026-11-17 b127: refined; Implementations line from the beads repo study; statement unchanged
- 2026-11-17 b133: refined with the OpenFastTrace repo study; statement unchanged
- 2026-11-17 f-b127: beads Implementations line removed (verifier b127, log 17657): the signature records execution context, not who authors the commit; moved to record-harness-version
