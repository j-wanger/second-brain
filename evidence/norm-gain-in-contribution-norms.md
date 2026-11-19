---
name: "The norm gain sat in contribution norms, not behaviour"
kind: finding
attached_to:
  - {to: start-file-flags-partial-knowledge, as: evidence+}
---
With mined norms, one model's contribution-norm compliance (tests, docs, changelog, style, typing) rose 15.5 points from about a third; behavioural norms, near 96%, moved under half a point, interval spanning zero. That arm's prompt also asked for tests and docs.

## Sources
- sources/repos/SYSUSELab__RepoNorm.md: data/expected.json; one model against no knowledge, one run per task; confound: the knowledge arm replaces the prompt templates with a workflow asking for tests, docs and diff review, while the raw arm keeps defaults

## History
- 2026-11-17 b104: created from the RepoNorm repo study
- 2026-11-17 f-b104: prompt-template confound added to the statement and Sources line (verifier b104, log 14992): the gain sits in the norms the knowledge arm's prompt asks for
- 2026-11-19 b169: sign on keep-loaded-context-small changed from evidence+ to evidence- (consolidation role flag): more always-loaded content (mined norms) raised compliance, which limits the claim, as its sibling omitted-conventions-broke-every-run does
- 2026-11-19 f-b169: verifier b169 (log 22613): detached from keep-loaded-context-small (the b169 sign flip assumed always-loaded content, but the norms are an on-demand file tree behind a short start file) and attached as evidence+ to start-file-flags-partial-knowledge, the delivery technique the knowledge-vs-none arms measure; prompt confound kept
