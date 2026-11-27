---
name: "Report each guard's fires and precision as a diagnostic"
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
  - {to: scaffolding-expires-with-the-model, as: technique}
---
Per-guard fires and precision prompt review; silence or overrides do not establish uselessness. Protected controls retain their separate change path.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: the note's lesson from the per-gate audit
- notes/items/arxiv-org-abs-2608-23550.md: recommendation: log when each rule would have applied; the note adds that a tool-held rule never firing in a month is a deletion candidate
- notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md: a guard with zero real catches in a labelled window is a cut candidate unless its rare catch is costly (the note's lesson; unmeasured)
- notes/items/gh-qybaihe-mu.md: proposed: an off/shadow/active switch and one ledger line per firing for each guard; cut guards that never change an outcome over a set window
- notes/items/arxiv-org-abs-2611-03434.md: a guard that never fires over N runs, counted from transcripts, is a removal candidate (the note's application; unmeasured); zero fires in N runs still allows a rate near 3/N; an irreversible-event guard stays despite catching nothing (scaffolding-expires-with-the-model bound)

## History
- 2026-11-16 b33: created from Reason Less, Verify More
- 2026-11-16 b33: Sources line added from When Do Not Is Not Deny
- 2026-11-16 m-b31: Sources line from CLEO, merged from never-firing-guard-is-removal-candidate (b34 lane duplicate of this b33 technique)
- 2026-11-16 b35: Sources line added from the PreToolUse secret-hook post
- 2026-11-16 b38: Sources line from mu
- 2026-11-16 f-b34: also attached to scaffolding-expires-with-the-model as a technique, with a note against its zero-count bound (verifier b34, log 4515, on the CLEO rule merged in from never-firing-guard-is-removal-candidate: a guard that never fires has no unacted findings, so removal of unused aids is its home)
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b41: Sources line from AgentSpec
- 2026-11-16 f-m-b35: CLEO line's counter-clause and the 'the note's lesson' and 'recommendation:' attributions restored (verifier m-b35, log 5392); statement unchanged
- 2026-11-16 f-m-b35: statement reworded shorter, meaning kept, and the restored CLEO clause written tightly, so the restored text fits the 150-word cap without shortening any other source's line
- 2026-11-16 m-b39: union-merge duplicate of the arxiv-2611-03434 line removed (the fix lane's longer wording kept); b41 AgentSpec bare Sources line removed for room: the 150-word cap cannot hold it beside the fix lane's restored text, and AgentSpec's measured always-overruled categories stay in always-overruled-rule-categories; statement unchanged
- 2026-11-16 f-fix-b39: "or overridden" reworded minimally to "or whose fires are overridden" (and "not per bundle", which the name keeps, dropped for room) (verifier fix-b39, log 6108): the original meant the guard's fires were later overridden; the full original wording does not fit the 150-word cap
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
