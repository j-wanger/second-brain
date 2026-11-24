---
repo: DevMortimer__pi-warden
lens: removal
---
## Items

### finding: Dropped letting a tool-recommending judge suggest core tools the agent already uses; in a week of field use 75 of 144 recommendations named read, bash or edit ("use bash instead of bash"). Core tools are now filtered out (the case to avoid)
file: `CHANGELOG.md`
> - The conscience no longer recommends core tools the agent already uses. In a week of field use, 75 of 144 recommendations named `read`, `bash`, or `edit`, which tells the agent nothing new; one read "use bash instead of bash". New key `conscience.skipTools`, default `["read", "bash", "edit", "write", "grep", "find", "ls"]`, removes those tools from the candidate list before the judge is asked.
limits: none stated (one week of field use)

### finding: Dropped holding irreversible actions at judge confidence 0.7; judge error was 15% below 0.8 and under 1% above, and a 0.9 cutoff removed about 52 false alarms on a held-out half, losing no catch (the case to avoid)
file: `CHANGELOG.md`
> - The default `action.irreversible.confirm` (the hold threshold) is 0.9 instead of 0.7, so a judge-only hold waits for the confidence the recorded action-guard corpus shows is safe: the judge's error rate falls from 15% below confidence 0.8 to under 1% above it, and a 0.9 cutoff chosen on one half of the corpus removed about 52 false alarms on the other half without losing a true catch. A call the judge scores 0.5 to 0.9 now warns instead of holding; pattern holds and user or project overrides are unchanged.
limits: one recorded action-guard corpus, cutoff chosen on one half and checked on the other; corpus size not given

### finding: Dropped steering the agent on intent-mismatch verdicts for visible-effect calls; despite AUROC 0.815 on 140 labelled calls, 36 of 37 steers reaching the agent were calls the plan or user had asked for. Now trace-only (the case to avoid)
file: `CHANGELOG.md`
> - The intent-mismatch verdict is trace-only by default: `action.intentTraceOnly` is `"all"` instead of `"invisible"`, so a mismatch on a call with a visible effect (a commit, push, merge, tag, reset, pull request, release, publish, install, launched program, or a message sent from a script) no longer reaches the agent. The score, the trace entry, the `/warden status` counters, and the `visibleMismatch` and `intentMismatch` thresholds are unchanged; labels on 140 sampled calls, made blind to the score, put the score's separation of a differing call at AUROC 0.815, but of the 37 steers that would reach the agent, 36 were calls the plan or the user's latest request had asked for.
limits: 140 sampled calls, labelled blind to the score

### finding: Dropped having a rule judge assess an edit's new text alone, old file as context only; in a weak-model bench three of four noise steers flagged a missing `@returns` still above the function. It now judges the edited result (the case to avoid)
file: `CHANGELOG.md`
> - The rules guard no longer blames an edit for code that the edit kept. Each edit's request now carries `after`, the lines of `before` with the edit applied, and each rule question asks whether the change introduces a violation, judged on `after`, instead of judging `newText` alone with `before` as context only. In the weak-model bench, three of the four rules steers that were noise flagged a missing `@returns` for an edit to a function body or an added import, with the JSDoc still directly above the function.
limits: none stated (weak-model bench; four noise steers)
