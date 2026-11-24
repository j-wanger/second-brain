---
repo: asheshgoplani__agent-deck
lens: measure
docs_read: [bench/baseline/github-ubuntu-latest.md, bench/baseline/linux-arm64.md, bench/baseline/original-main-linux-arm64.partial.md, bench/evidence/group-fleet-after.md, bench/GROUP_ACTIVITY.md, bench/REPORT.md, bench/verification/hooks-linux-arm64.md, bench/verification/remote-linux-arm64.md]
---
## Items

### finding: Polling the status of 100 mixed Claude/Codex/shell agent sessions: the status-loop fix cut list time from 23,600 ms to 486 ms p50 and tmux calls from 4,020 to 102; status pass 80.0% lower.
file: `bench/REPORT.md`
> At 100 sessions, the corrected original-main and health-stack observations are:
file: `bench/REPORT.md`
> | List, ms | 23,600.134 / 27,110.836 | 486.200 / 570.546 | 97.9% lower |
> | List tmux calls | 4,020 / 4,096 | 102 / 102 | 97.5% fewer |
> | Status pass, ms | 1,814.003 / 3,101.156 | 363.218 / 1,001.814 | 80.0% lower |
> | Status tmux calls | 3,485 / 3,526 | 183 / 185 | 94.7% fewer |
file: `bench/REPORT.md`
> This is a comparison of production revisions including both runtime-health and status-loop changes, not an isolated causal estimate of health instrumentation overhead. The corrected fixture verifies the observed Claude/Codex/shell mix after listing. The count reductions support the status-scan improvement; shared-machine timing and only three runs limit precision. Missing original 500-session and resource readings remain unknown. The strict full-baseline comparator is not appropriate for silently accepting that missing coverage.
file: `bench/REPORT.md`
> | Status pass | 50.657 / 60.193 | 363.218 / 1001.814 | 2012.982 / 3435.681 |
limits: N=3 per fleet size on a shared Docker arm64 host, labelled exploratory; agents are local prompt scripts, not live model sessions; compares two production revisions bundling two changes; original 500-session run timed out (censored); at 500 sessions the fixed stack still takes 2.013 s p50 per status pass, over its 250 ms budget.
