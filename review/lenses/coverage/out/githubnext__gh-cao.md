---
repo: githubnext__gh-cao
lens: coverage
---
## Items

### finding: Secondhand research note: MemLineage's signed memory ancestry showed zero attack success only on a finite harness with six banking pairs; parent omission, diluted edges and longer laundering chains can fail open
file: `adr/research/campaign-knowledge-service.md`
> | MemLineage | Signed ancestry, conditional trust propagation, sensitive-action gate [82](https://arxiv.org/html/2605.14421v1) | Prevent memory from laundering authority; signatures prove origin/integrity, not truth |
file: `adr/research/campaign-knowledge-service.md`
> MemLineage's zero-ASR finite harness and six banking pairs are conditional evidence. Parent omission, diluted edges and longer laundering chains can fail open; trusted inference is assumed, multi-host replication untested, attention attribution deferred, and stricter defaults trade utility for protection. Record permissible input identifiers/versions at the service boundary; require independent current authority for actions.
limits: Secondhand reading of one paper in a design-research note; finite harness, six scenario pairs, trusted inference assumed, multi-host replication untested.
decision: agent-memory/3 (condition): Provenance tags propagated through derived entries can fail open; the note pairs them with independent current authority for actions rather than trusting lineage alone.

### instance: A Git-backed shared memory design notes that anyone with read access to the backing repository can read other paths and history: folders, sparse checkout and orphan branches are not access control (unmeasured)
file: `adr/research/campaign-knowledge-service.md`
> A principal with backing-repository read access can obtain other paths/history: folders, sparse checkout and orphan branches are not ACLs. Align disclosure groups or use an explicitly trusted service; do not give agents broad tokens. Target-local refs remain an explicitly authorized topology, not control-policy authority. [96](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/managing-teams-and-people-with-access-to-your-repository)
decision: agent-memory/3 (condition): Plain files in one repo set the sharing scope to the repo's readers; when memory scopes differ by person, the file store must split along disclosure groups or sit behind a service.
