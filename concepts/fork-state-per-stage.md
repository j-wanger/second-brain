---
name: "Isolate stages on copies of a verified state where the question needs it"
aliases: [snapshot and branch, stage isolation]
kind: process
parent: null
theme: evaluation
io: {input: "a multi-stage test (write, then use, then cleanup)", operation: "where independent comparison or stage isolation fits the question, verify and snapshot the state after a stage and run later stages on separate copies, checking shared caches and services", output: "per-stage results from a verified common starting state, with remaining shared state disclosed"}
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: small-shards-localize-failures, type: overlaps, why: "shared: isolate parts so one failure does not blur another; differs: this splits stages of a run, that one splits one change"}
  - {to: tests-own-their-data, type: overlaps, why: "shared: isolate state so one failure cannot spoil another measurement; differs: that idea keeps each test off shared mutable data"}
  - {to: freeze-accepted-stages, type: overlaps, why: "shared: check the state after each stage; differs: this isolates stages to measure them, that one keeps passed work fixed so a retry starts from it"}
  - {to: agent-writable-state-is-attack-surface, type: overlaps, why: "shared: snapshot persistent state around a run; differs: that one diffs to see what changed, this one branches to isolate later stages (via diff-persistent-state)"}
---
Where independent comparisons or a downstream stage need isolating, run each on its own copy of a verified state, checking shared caches and services. Tests of recovery or learning keep the real sequence.

## Implementations
- bound: notes/items/gh-msr-orchard-execcritic.md: resetting one persistent verifier with git reset and clean between checks leaves ignored files behind, so later checks are not on a clean copy (the authors' known boundary)
- bound: notes/items/gh-smol-machines-smolvm.md: a live RAM fork resumes the source's running processes, so state the warm-up left in memory reaches every variant; for scoring, boot each variant fresh from a frozen disk (unmeasured)
- bound: notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: silent best-effort removal is fine where leftovers do not change a later result (unmeasured)
- notes/items/gh-openai-symphony.md: workspaces persist across retries, which suits a product but in an experiment leaks state between attempts (the note's reading; the case to avoid)
- notes/items/gh-codeintegrity-ai-mutahunter.md: Mutahunter copies each mutant over the real file and restores it, unsafe for parallel runs and isolation evidence (the case to avoid; unmeasured)
- notes/items/arxiv-org-abs-2406-04531.md: grading by exec() in the grader's own process with a signal timeout is Unix-only, can leak state between tests and isolates nothing (the case to avoid)
- notes/items/arxiv-org-abs-2607-27080.md: MemSecBench runs execute on a copy of the verified poisoned store and forget on another independent copy
- notes/items/gh-e2b-dev-e2b.md: E2B forks many sandboxes from one warmed sandbox, so every variant starts from identical prepared state; worth it only once setup time is shown to matter (unmeasured)
- +6 more like these: notes/items/gh-smol-machines-smolvm.md; notes/items/gh-dagger-container-use.md; notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md; sources/repos/VectorSpaceLab__AgentSWE.md; sources/repos/superradcompany__microsandbox.md
- notes/items/gh-smol-machines-smolvm.md: warm one machine, park it at a ready point, and branch many identical live children from that frozen checkpoint, each on private disk overlays
- notes/items/gh-dagger-container-use.md: every command starts a new container from the previous state and stores its ID, even on a non-zero exit, so any step's state can be forked later (unmeasured)
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: a harness that removes a run folder reports a failed cleanup instead of swallowing it, since a leftover folder can contaminate the next run (unmeasured)
- sources/repos/VectorSpaceLab__AgentSWE.md: each hidden case runs on a fresh writable copy of the frozen agent with a fresh runtime folder, and the hidden broker must start at zero calls; per-case broker deltas are recorded (unmeasured)
- sources/repos/superradcompany__microsandbox.md: a full sandbox snapshot captures disk, memory and processes, and each restore creates a new sandbox, leaving the source unchanged (unmeasured)
- sources/repos/superradcompany__microsandbox.md: install the agent toolchain once, record an integrity-checked snapshot, and boot each worker from it with its own writable layer, since installation often costs more than boot (unmeasured)

## History
- 2026-11-15 b3: created from MemSecBench
- 2026-11-16 s2: hub review v2 applied (signed off): hub unattributed-results
- 2026-11-16 b11: overlaps relation to tests-own-their-data added; statement unchanged
- 2026-11-16 b12: overlaps relation to small-shards-localize-failures added; statement unchanged
- 2026-11-16 b14: bounded with the ExecCritic repo; statement unchanged
- 2026-11-16 b15: freezing-stages-beat-final-check (evidence+) attached from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 f-b15: freezing-stages-beat-final-check (evidence+) moved off this idea to freeze-accepted-stages, and an overlaps relation to it added (verifier b15: the b15 attach was a different claim); statement unchanged
- 2026-11-16 b21: refined with container-use; statement unchanged
- 2026-11-16 b22: refined with Symphony; statement unchanged
- 2026-11-16 b63: refined with smolvm; statement unchanged
- 2026-11-16 b68: refined with E2B; statement unchanged
- 2026-11-17 b70: refined with Mutahunter; statement unchanged
- 2026-11-17 m-b67: b68's E2B line shortened after the union merge put the idea 5 words over the body cap; statement unchanged
- 2026-11-17 f-m-b67: b68's E2B line restored verbatim (verifier m-b67, log 11017): the m-b67 trim rewrote another source's line and lost the hedge 'is shown to matter'; the 5 words come back from b70's Mutahunter line, the line that pushed the body over, as the verifier suggested ('grade on copies', the note's own harness remark, and two filler words dropped); statement unchanged
- 2026-11-17 b78: refined with the Node fs.rm docs study; statement unchanged
- 2026-11-17 b78: refined with TESTEVAL; statement unchanged
- 2026-11-17 b108: Implementations line from the AgentSWE repo
- 2026-11-17 b122: refined with the E2B repo note; statement unchanged
- 2026-11-17 f-b116: fork-builder-for-every-condition (technique) moved here from ablation-ladder (verifier b116); statement unchanged
- 2026-11-17 f-b122: verifier b122 (log 16974): E2B repo line removed; the idea already holds E2B's forking of many sandboxes from one warmed sandbox from the earlier note; statement unchanged
- 2026-11-18 b158: microsandbox snapshot line added; statement unchanged
- 2026-11-18 b158: microsandbox warm-worker line added; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 evaluation closeout: io.operation revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); io.output revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal fork-state-per-stage@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
