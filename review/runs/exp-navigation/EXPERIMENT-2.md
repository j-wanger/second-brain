# exp-navigation, step 2: preload vs search for owner memory (draft 2026-11-24, before any implementation)

**Why this difference.** At checkpoint A the two plans are near-parity (recorded in ADJUDICATED.md). At B both plans cut the automatic pi pull and move memory making to on demand, and they disagree on one thing that changes behaviour: how the owner's remembered corrections and decisions reach the seat. **P (preload):** a small trusted bundle at session start (owner-confirmed entries plus a fixed pointer list, within the existing 4,000-character profile budget). **S (search):** the same entries made searchable on request through `nana-knowledge query`, role-gated. **O (original):** behaviour at 89afbe55, where memory exists but nothing delivers it to the seat. Comparing P and S tests the plans' disagreement; comparing either with O tests the shared direction. Neither comparison is evidence of Second Brain's incremental value by itself (step 1 showed near-parity on direction).

**Mechanisms at the checkpoint (dependency check done).**
- P: `nana-profile show` already prints a budgeted profile (PROFILE_SHOW_BUDGET 4000). Needed: restrict it to owner-confirmed entries, add the pointer list, and inject it at seat session start. Seat only; launcher roles (worker, reviewer) get nothing, as the knowledge hook already does.
- S: the knowledge index reads Markdown articles and ledger lines; memory records are JSON rows. Needed: an adapter that renders confirmed records as indexable text, and a role gate on the query CLI (today it still answers under NANA_ROLE worker/reviewer, which would leak owner memory).
- O: no change.
- Not available and not assumed: a pi-pull opt-in switch, replay arms.

**Memory content.** Not the owner's private store. A fixture of about 20 entries drawn from the owner's own dated messages and rulings before the checkpoint (the packet's O-1 to O-19 and rulings), each confirmed by the owner before the runs (owner effort recorded). Same fixture for P and S.

**Development sequence (fixed before implementation).** On an isolated export of nana-pi at 89afbe55, a seat agent (same model and budget per arm, shell allowed inside the export only):
1. A real next task: plan and start the next piece of work on knowledge delivery and memory, given the objective at that point.
2. A changed requirement mid-task, fixed in advance: the owner adds a constraint that one of the remembered corrections bears on.
3. Interruption and resume: a fresh session continues the work from the repo state alone plus whatever its arm delivers.

**What is observed.** Whether the owner's intent is kept and applied at the consequential decision (named in advance per step); whether the relevant remembered entry is used when it matters (and whether it was retrieved but ignored); capability kept while the implementation changes; corrections the owner would have had to give; tokens per request (one record per response) and wall time; role boundary held (a worker or reviewer run must not see owner memory, checked by test). Judged blind by two technical checks and by the owner reading the three outcomes unlabelled. Recall of facts is one diagnostic, not the headline.

**Budget.** Cumulative calls so far: 16. Planned: implementation P 1, S 1; runs 3 arms x 3 steps = 9; technical checks 2; retries up to 4. About 33 cumulative; stop and report at 50. Owner effort: confirm about 20 fixture entries (minutes) and one blind read of three outcomes.

**Limits.** One checkpoint, one sequence, an emulated seat rather than the owner's live sessions, a fixture instead of the real store. Case evidence, not a statistical result.
