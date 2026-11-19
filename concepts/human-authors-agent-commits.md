---
name: The person running an agent authors its commits
aliases: [agent as co-author, commit accountability]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
Record the person who runs a coding agent as the author of its commits, responsible for the change, and credit the agent only as co-author. Use a real identity, not a sandbox placeholder.

## Implementations
- sources/repos/datalad__datalad.md: CONTRIBUTING.md forbids an assistant as commit author and placeholder sandbox emails, which squatter accounts can claim (unmeasured)
- sources/repos/gastownhall__beads.md: agent commits carry a runtime-model-reasoning signature on behalf of the user, with unknown-model as a placeholder rather than a guessed model name (unmeasured)
- sources/repos/itsallcode__openfasttrace.md: the contribution policy accepts AI-assisted code but refuses pull requests submitted directly by agents; a real person must be responsible (unmeasured)
- sources/repos/pytest-dev__pytest.md: pytest closes purely agent-generated pull requests; a human must have reviewed, understood and owned the change, and agents are credited in Co-authored-by trailers (policy, unmeasured)
- sources/repos/vitest-dev__vitest.md: the repository's AGENTS.md forbids visiting agents from opening PRs, issues or comments without the operator's manual approval, and from pretending to be human (unmeasured)
- sources/repos/vitest-dev__vitest.md: the PR template tells AI agents not to open a PR whose code no real human approved; fully automated issues and PRs are labelled and closed after 1 day unless a person responds (unmeasured)
- sources/repos/webpro-nl__knip.md: the contribution policy accepts AI-written code but rejects issues and pull requests opened by agents without a person who reviewed them and stands behind them (unmeasured)

## History
- 2026-11-17 b121: created from the DataLad repo study
- 2026-11-17 b127: refined; Implementations line from the beads repo study; statement unchanged
- 2026-11-17 b133: refined with the OpenFastTrace repo study; statement unchanged
- 2026-11-17 f-b127: beads Implementations line removed (verifier b127, log 17657): the signature records execution context, not who authors the commit; moved to record-harness-version
- 2026-11-18 b162: refined with the Vitest repo study; statement unchanged
- 2026-11-18 b162: refined with the Vitest repo study (maintainer-side rule); statement unchanged
- 2026-11-18 b163: refined with a second knip repo study; statement unchanged
- 2026-11-19 f-b150-lens: verifier b150-lens (log 20033): Implementations line from the pytest repo study, moved from independent-verifier; statement unchanged
