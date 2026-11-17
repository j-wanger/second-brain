---
repo: Quantum535__concurrent-agentic-prs-replication
url: https://github.com/Quantum535/concurrent-agentic-prs-replication
commit: 3f5970588c412b43b50ddb67a68b38ecffdca70d
studied: 2026-11-16
files_read: [README.md, build_sample.py, run_replay.py, analyze.py, rq3_rates_full.csv, rq3_taxonomy_full.csv]
---
Replication package for an empirical study of AI coding agents opening pull requests at the same time in the same GitHub repository: it samples co-active PR pairs from the AIDev-pop dataset and replays a real three-way git merge of each pair to measure textual conflict rates.

## Items

### 1. finding: Concurrently open agent PRs in the same repo conflict often, and more across agents: intra-agent pairs conflicted 119/601 = 19.8% (95% CI [16.8, 23.2]), cross-agent pairs 48/115 = 41.7% (95% CI [33.1, 50.9]).
file: `README.md`
> Headline numbers derivable from this file: intra-agent 119/601 = 19.8%
> (95% Wilson CI [16.8, 23.2]); cross-agent 48/115 = 41.7% (95% CI [33.1, 50.9]);
> 716/747 evaluable (95.8%).
file: `README.md`
> tables (interval-sweep co-activity; one pair per distinct repository;
> 625 random intra-agent repos, seed=42, plus **all** 122 cross-agent repos).
file: `run_replay.py`
> mt=run(["git","merge-tree","--write-tree","pra","prb"],d,60)
limits: one pair per repository (the first overlapping pair found by the sweep); 625 intra-agent repos sampled with seed=42 and all 122 cross-agent repos; 716/747 pairs evaluable; PR heads fetched live, 25 of 747 already unavailable at run time; measures textual git conflicts between the two PR heads only, not semantic conflicts.

### 2. finding: Conflicts between concurrent agent PRs fall mostly in source code, not in lockfiles or config: Source Code 84.4% of 1,646 conflicted files, Config & CI 4.0%, Manifest & Lockfile 3.9%, Docs & Text 2.6%.
file: `README.md`
> Conflicted-file category counts (Source Code 84.4%, Other/Assets 5.1%,
> Config & CI 4.0%, Manifest & Lockfile 3.9%, Docs & Text 2.6% of 1,646 files).
file: `analyze.py`
> if is_manifest(b,path): return "Manifest & Lockfile"
limits: same sample as the conflict-rate finding; categories assigned by file name and extension rules in analyze.py.
