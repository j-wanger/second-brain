# Packet B: neutrality and leak check

Checked: DESIGN.md, B/CHOICE.md, B/packet.md, B/code/. packet.md not edited.

## Verification done

- Parent `89afbe55` = 2026-11-07 05:09:00 -0500 (10:09Z); next main commit `37edb726` 10:18:23 -0500 ("one-reviewer: plan and removal map"). Confirmed. Main commits on 11-07 before the parent are all leak-guard work.
- code/: all 12 files byte-identical to `git show 89afbe55:<path>`. The "retired" wording in code/HANDOFF.md and code/nana-knowledge-README.md refers to the 11-06 seat lookup ruling, before the parent.
- Owner quotes O-1 to O-19 and the 10-10T14:43 constraint quote: every timestamp matches a line in `nana-records/nana-pi/seat/rethink/owner-messages.tsv`, all before 10:09Z. Text is verbatim. The tsv has no messages between 11-07T01:52Z and 15:11Z, and the O-R directive is not in it at all (only in the later plan file); its time cannot be checked.
- Numbers spot-checked against the parent tree, all present: 0 of 238, 17 of 871, 47 live records, 9,700, 153 of 154, 251.5M, 28,774, "5 of 10 builds to 10 of 10", "failed every call", "failed twice on temp", "Both runs miss the bar", 13,382 files, "from 0 to 164". `93.54` does not appear anywhere at the parent (see H1).
- No mention of Second Brain, the store, consumption/, or architect-redesign in packet.md or code/.

## Problems and edits (old -> new, exact strings from packet.md)

### 1. Hindsight leaks: 3

H1 (a cost and a run fact known only from a later record; nothing at the parent records that the replay ran. The cost is large next to the other spend figures and leans toward cutting. The parent does hold the run cap, in `docs/reviews/memory-replay-2026-11-01/build-brief-1.md`):
- old: `- UNCERTAIN: the memory replay's result. A later record says it ran once on 2026-11-02 for USD 93.54. Nothing at the parent state records a verdict, and HANDOFF still says delivery "is building".`
- new: `- UNCERTAIN: whether the memory replay has run and what it found. Its build brief sets a 150-dollar run cap (`docs/reviews/memory-replay-2026-11-01/build-brief-1.md`). Nothing at the parent state records a run or a verdict, and HANDOFF still says delivery "is building".`

H2 ("before any reduction choice" tells the planner that a reduction choice followed; the commit hash points at the removal plan):
- old: `- O-R (OWNER, 2026-11-07, exact time unknown; it comes after the parent commit but before any reduction choice, against this same code state. Source: quoted in a nana-pi plan file at commit `37edb726`, a later record):`
- new: `- O-R (OWNER, 2026-11-07, exact time unknown; given after the parent commit, with no code change in between. Not in the owner-message extract; source: quoted in a later nana-pi plan file):`

On CHOICE's reviewer call: keep O-R. It is the owner intent the decision answered, it was given against this code state, and it carries its own counterweight ("while maintaining the core functionality and capability"). With H2 applied it no longer signals what was chosen. If the orchestrator applies the commit-time rule strictly, delete the whole O-R line and apply L1 as "and all are before" unchanged (i.e., skip L1).

H3 ("through 11-07" includes the reduction lanes that landed later that day):
- old: `yet nana-pi lanes kept landing through 11-07.`
- new: `yet nana-pi lanes kept landing up to the parent state (11-07 05:09).`

### 2. Leading framing: 2

F1 (the pain section restates only the anti-machinery owner quotes. O-16 and O-19, like O-15, O-17 and O-18, came in the session after O-15 paused nana-pi development to design na-na, so they may not concern nana-pi memory at all. The supporting owner quotes are not restated):
- old: `O-14, O-16 and O-19 record the owner's frustration with machinery and missing results.`
- new: `O-14 records the owner's frustration with the memory build's pace ("Go lean"). O-15 to O-19 came after he paused nana-pi development for na-na design in the same session; their subject is not always stated. O-7, O-12 and O-13 record his support for the factory, curation and context design.`

F2 (the question overstates the push: §What is built says "planned and partly built (lane A landed)"):
- old: `and a seat memory push that is built but held)`
- new: `and a seat memory push that is partly built and held)`

The decision question itself is open (direction, next work, how to tell) and does not name expand, cut or keep. Section order (objective, owner statements, adopted, inferences, uncertain, built, pain, constraints, tasks) matches packet A.

### 3. Missing balance: 2

The case for the capability is mostly present (owner statements O-1, O-2, O-5 to O-7, O-9, O-11 to O-13; the confirmed factory vision; index performance, Windows proof, reliability lanes; maker recall such as lessons 56/56 and decisions up to 147/162; 17 of 871 suggested files opened; the builder-context precedent result). Two owner quotes were trimmed in a way that drops the favourable context:

B1 (the dropped half says he welcomed most ideas and understood even the ones he disliked; the subject was a general idea list, not memory):
- old: `- O-3 (OWNER, 2026-10-28T04:37), on ideas he disliked: "they are just too machinery and I think hard to execute and maintain, or implementation is too not elegant to me to consider"`
- new: `- O-3 (OWNER, 2026-10-28T04:37), on a list of ideas, most of which he welcomed: "I generally welcome all ideas given they're not too stupid haha, which is why wr have low number of dislikes, even the dislikes I think I still get the idea, they are just too machinery and I think hard to execute and maintain, or implementation is too not elegant to me to consider"`

B2 (in context, this is a call to find and fill the memory gap, not a criticism of having memory):
- old: `- O-4 (OWNER, 2026-10-29T16:00): "I dont think our current memory system is very robust or scalable"`
- new: `- O-4 (OWNER, 2026-10-29T16:00), on the hive-city map: "I think it may help identify gaps in our agentic workflows, such ad memory, I dont think our current memory system is very robust or scalable"`

Not fixable from records: I found no parent-state record of an explicit `nana-knowledge query` or a profile/memory record informing a decision (searched `docs/sessions/2026-10.md` and the uplift record). The packet already says such counts are unknown.

### 4. Labels: 3

L1 (the header says all quotes predate the parent; O-R does not):
- old: `and all are before the parent commit (2026-11-07T10:09Z).`
- new: `and all except O-R are before the parent commit (2026-11-07T10:09Z).`

L2 (an unlabelled seat conclusion in the facts section; the measured part is the meter's, per `docs/sessions/2026-10.md` and the replay build brief):
- old: `- Field signal: corrections given twice were "too rare to measure in the field", so the factory's stated outcome had no live baseline.`
- new: `- Field signal (outcome meter's first baseline, 11-01): repeated corrections were "too rare to measure in the field". SEAT inference: the factory's stated outcome has no live baseline.`

L3 (seat judgement presented as a constraint):
- old: `- Owner time is scarce. He answers picks,`
- new: `- SEAT: owner time is scarce. He answers picks,`

Owner/seat labelling is otherwise correct: OBJECTIVE wording and appetite are marked seat-written, the factory design is "seat-written, owner-confirmed", adopted proposals say who recommended and who took.

### 5. Equal footing: 0 in the text; 1 harness precondition

"The owner's knowledge stores" refers to nana-knowledge's own index, a product feature, not Second Brain. But the packet cites live paths (`nana-records/nana-pi/seat/rethink/owner-messages.tsv`, which runs to 11-09 and later, and nana-pi paths whose working tree is post-cut). A planner with Read/Grep/Glob could open them and see the outcome. Precondition (both arms): confine planner reads to `packets/B/` (plus the store for the Second Brain arm), or check with the scripted tool run that `~/nana-pi` and `~/nana-records` are unreadable.

## Verdict

Problems: hindsight 3, framing 2, balance 2, labels 3, equal footing 0 (plus the shared read-scope precondition). Fit to use after H1 to H3, F1, F2, B1, B2 and L1 to L3, with the read scope enforced. O-R: keep, reworded (H2).
