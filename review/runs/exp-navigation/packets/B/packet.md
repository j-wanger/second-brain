# Decision packet B: nana-pi knowledge delivery and memory, 2026-11-07 morning

State: nana-pi main at `89afbe5598bd0ded716df1fe8c57515122f4fda6` (2026-11-07 05:09 -0500). Every fact below is from that state or earlier, except where a label says otherwise. Paths are in the nana-pi repo unless prefixed `nana-records/`.

## Decision question

nana-pi carries two connected capabilities: **knowledge delivery** (a local full-text index of the owner's knowledge stores, an explicit `nana-knowledge query`, and an automatic pull that puts search pointers into every pi session prompt) and a **memory factory** (making memory records from transcripts and reviews at every land and at Claude Code session end, model shaping, owner-reviewed curation, a private owner profile and project store, outcome instruments, and a seat memory push that is partly built and held). Taking the owner's statements and the evidence below into account, what direction should nana-pi take for these two capabilities, what should the next piece of work on them be, and how would you tell whether it worked?

## Product objective

`OBJECTIVE.md` (seat wording, 2026-11-02, written when the owner asked for an objective file; "the owner can change it"):

- **Objective:** "nana-pi is the shared toolkit and experience for building products with agents: the pi pack, the seat and its builders and reviewers, setup, the desk and project templates."
- **Current priority (since 2026-11-02):** "craft each role's context by design, builder first, measured by drop tests; memory delivery and the knowledge pull follow from what those tests show." Appetite (seat-proposed): "memory delivery stays held until the replay test and curation of the current records say what to deliver; the knowledge pull's design is revisited from the drop-test findings. Review on: 2026-11-16."
- Rules in the same file: "Design leads machinery: must-meet tests come before code; surfaces are feel-validated by use."

`HANDOFF.md` at the same state still says "Current priority: discovery (the owner, 2026-10-27)... Review on 2026-11-10" and "The memory factory runs as lanes under its design document. Seat memory delivery is building." The two files disagree on the priority line (see Uncertain reconstructions).

Memory factory vision (`docs/memory-factory-design-2026-10-31.md`, "Confirmed by the owner on 2026-10-31"): "Every agent starts its task holding what it needs to act as if it remembers the work, and nothing that misleads it." Measured outcome: "fewer corrections the owner gives twice, fewer decisions asked twice, and fewer review findings that recur, with no agent's context larger than today's baseline."

Knowledge pull purpose (`packages/nana-knowledge/README.md`): an audit found "72 grounded research articles with zero reads, ten knowledge wikis unqueried since June. Research only gets used when it is surfaced *at a live decision*."

## Owner statements

All OWNER. Unless a path is given, the source is `nana-records/nana-pi/seat/rethink/owner-messages.tsv`, a later extraction of the owner's messages from transcripts. Each line keeps its original timestamp (logged as UTC), and all except O-R are before the parent commit (2026-11-07T10:09Z). Quotes are verbatim, including typos.

- O-1 (OWNER, 2026-10-12T16:48): "Is it worth adding some sort of worker persistency? Like on the same project, right now each session the worker starts without any prior context, what if we persist some lessons or errors they made for them? Or thats not worth considering"
- O-2 (OWNER, 2026-10-16T04:01): "does nana make the agentic development experience consistent from session to session, whats persisted, how easy ... is it for a new agent to pick up a nana adopted project, how consistent (reliance on prior memory) is it, and how easy can a new agent pick up and understand any existing project with nana consistently"
- O-3 (OWNER, 2026-10-28T04:37), on a list of ideas, most of which he welcomed: "I generally welcome all ideas given they're not too stupid haha, which is why wr have low number of dislikes, even the dislikes I think I still get the idea, they are just too machinery and I think hard to execute and maintain, or implementation is too not elegant to me to consider"
- O-4 (OWNER, 2026-10-29T16:00), on the hive-city map: "I think it may help identify gaps in our agentic workflows, such ad memory, I dont think our current memory system is very robust or scalable"
- O-5 (OWNER, 2026-10-31T03:13): "the narrative in the city is pretty thin, which really suggests a vulnerable product, reader would doubt how do we make consistent products from this linear process, with no apparent artifacts, knowledge base, memory, framework, etc"
- O-6 (OWNER, 2026-10-31T14:45): "I think there are at least two memory type we need to build for, the agentic coding worker type for non-user facing agents, so workers, reviewers, include seat planning etc, and the user facing memory for seat to user conversations"
- O-7 (OWNER, 2026-10-31T15:22): "1 automatic saving; 2 private repo; But lets go through the research again, to make sure we are extracting the ideas, and not simply write them off because maybe lack of evidence, what I want is almost like a memory factory(memory generation, management, maintenance, and auditing) which supports our context management of the different agents ... And I think it just takes experiments to get it right, as long as we have the right ideas"
- O-8 (OWNER, 2026-10-31T21:19): "we do not fold ideas into our lanes for no reasons, that means we have no design or implementation principals, we should have a clear vision we are building towards, in this case, we should know exactly why and how we want to build the memory lanes"
- O-9 (OWNER, 2026-11-01T00:16): "Private store, unless we promote it into nana requirements or rules, memory store never goes public; also consider what each stage needs to know what memory, and how dors memory retrieval happen, push or pull or hybrid"
- O-10 (OWNER, 2026-11-01T01:03): "I think its hard to design the memory system right if we don't even know whats important for agent context for each role, with evidence based on evals ... simpler starting points woild probably be builder context design"
- O-11 (OWNER, 2026-11-01T15:20): "Reading 1, with intention for progressive pull similar to reading 3 ... I think something along this line should exist and I'm curious if that can be the dedicated memory pull trigger"
- O-12 (OWNER, 2026-11-02T02:11): "Yes run the test, also we need memory curation lane, otherwise the memory is not usable"
- O-13 (OWNER, 2026-11-02T03:53; also quoted in `OBJECTIVE.md`): "our goal is to craft the builder (and eventually every role)'s context with craft and design, so this should really be the focus of our work, as without it, we lack understanding of what context matters, which really drives the memory and knowledge pull design as well"
- O-14 (OWNER, 2026-11-02T12:38 and 13:00): "the build progress is frustrating, I'm considering if we should go lean with the memory study, at this rate we will not get any results, theres too much mahcinery" ... "Go lean;"
- O-15 (OWNER, 2026-11-03T00:19): "we will use our nana pi session here to help design na-na, properly ... we are pausing nana-pi development". At 13:57: "we also should start real runs and not fall into more machineries to deal with imaginative problems again"
- O-16 (OWNER, 2026-11-04T12:24): "that was also my concern when we start building all the machinery but without getting any actual results."
- O-17 (OWNER, 2026-11-04T12:31), on a debug manual for agents: "I don't think the manual should be like always loaded instruction, right? Because you really only need it when you experience some bug. Then you can do like a manual lookup ... It's more like a progressive on-demand load. Something you can load on demand to look up for the right context for the right situation ... similar concept may be applicable to other situations"
- O-18 (OWNER, 2026-11-04T21:08): "maybe it should be positioned more as a validation first approach, where we think about how we validate the results, and drive changes through errors or findings from actual runs and validation instead of setting up an overwhelming amount of preventive tests"
- O-19 (OWNER, 2026-11-05T00:33): "Always think about if we are going through too much machineries, I'm surprised and disappointed we're still not making progress"
- O-R (OWNER, 2026-11-07, exact time unknown; given after the parent commit, with no code change in between. Not in the owner-message extract; source: quoted in a later nana-pi plan file): "start doing a reduction process on nana-pi, I want to cut down the extra unnecessary machineries while maintaining the core functionality and capability."

## Adopted proposals

- 2026-10-09: builders lose the automatic knowledge pull. The seat recommended it and the owner took it. "the seat and typed pi sessions keep it until the 2026-10-23 re-measure; `nana-knowledge query` stays" (`docs/sessions/2026-10.md`; rulings file: "Builder sessions get no automatic knowledge pull").
- 2026-10-31: memory factory design v2 (seat-written, owner-confirmed): six stations (making, shaping, storing, upkeep, checking, delivery), eight principles, a fold test, hybrid retrieval ("a budgeted push to every role, search only for the seat and planner"), and making "At the end of each session ... and as part of each land".
- 2026-10-31: owner profile. The owner chose automatic saving and a private synced repo. On issue 278 he took the defaults: saving off per machine until enabled, the seat saves to both profile and shared memory "until delivery lands".
- 2026-11-01: the owner chose the model extractor as maker and ruled that making runs "at the end of each seat session and as part of each land, never nightly". He also took the plan defaults: enabled repositories only, starting with nana-pi.
- 2026-11-01: the owner ruled that repeats are counted per interactions and that "a replay test comes next and judges the first memory delivery".
- 2026-11-01: curation. The owner picked "B: model + your review queue" over the seat's recommended deterministic upkeep (`docs/reviews/memory-curation-2026-11-02/plan.md`).
- 2026-11-01: first delivery, the seat's "reading 1": a small budgeted session-start bundle, with progressive pull intended later (`docs/reviews/seat-memory-push-2026-11-01/plan.md`).
- 2026-11-02: owner ruling: "delivery (seat-memory-push) does not land until the replay result is in and the current entries are curated" (curation plan).
- 2026-11-01: owner ruling that only four builder-context functions count as findings: constraints, precedent, lessons, output contract. 2026-11-06: owner took the seat's builder-context picks (#338 to #340): four lessons lines; "call it" precedent took reuse "from 5 of 10 builds to 10 of 10".
- 2026-11-06: the seat recommended dropping the Claude Code seat's per-prompt knowledge lookup and keeping the search command, and the owner took it (#342). The pi extension was left in place.

## Agent or seat inferences

- SEAT (knowledge README, 2026-11-06): "The pi extension stays, not because it measured useful: its 686 entries could not be matched to transcripts."
- SEAT (seat-pull-off plan A1): the pi pull stays because "no measure covers it"; a known-bug line records "pi seat sessions still pull... not measured useful."
- SEAT (uplift record, 2026-10-09): "97% of the pointers come from builder sessions whose prompt is the same boilerplate... prompts a person typed got 8 pointers, too few to bound."
- SEAT (outcome meter, 11-01): "repeats were too rare to measure, and the two runs agreed on none. That supports replay as the judge of the first delivery."
- SEAT (curation plan forecast): even after merges the store "would still need about 9,700 characters" against a 4,000 push budget, and "fits the delivery budget is a reported outcome of the owner's review, not a promise."
- SEAT (`OBJECTIVE.md` appetite): delivery held and pull revisited from drop tests. These are seat proposals, not owner words.

## Uncertain reconstructions

- UNCERTAIN: whether the memory replay has run and what it found. Its build brief sets a 150-dollar run cap (`docs/reviews/memory-replay-2026-11-01/build-brief-1.md`). Nothing at the parent state records a run or a verdict, and HANDOFF still says delivery "is building".
- UNCERTAIN: the current priority. OBJECTIVE.md (context craft, since 11-02) and HANDOFF.md (discovery, since 10-27) disagree. O-15 says nana-pi development was "pausing" on 11-03 to design a separate project (na-na), yet nana-pi lanes kept landing up to the parent state (11-07 05:09).
- UNCERTAIN: how often the seat reads the owner profile or the project store. No reader except `nana-profile show`, curation and the replay exists. The seat guide tells the seat to save automatically; read counts are not recorded.
- UNCERTAIN: usefulness of the pi pull in typed pi sessions (686 unmatched log entries).
- UNCERTAIN: per-run cost and frequency of automatic making. Caps are known (20 calls, 200,000 tokens per run, 1,000,000 per day); actual spend is in private ledgers not in the repo.
- UNCERTAIN: what "the na-na lessons" (a separate project) contribute. Its records are outside this packet.

## What is built and what works

**Knowledge (FEAT-003 index, 69 rows; FEAT-004 retrieval, 34 rows):**
- SQLite FTS5 index over the owner's stores. Measured: 13,382 files / 182 MB, "11.0 s cold, 0.1 s for a no-op rebuild, 273 MB"; a query takes ~8 ms. Discovery of repo `docs/`, `research/` and `knowledge/` folders; on 10-09 the-hive's docs went "from 0 to 164 indexed".
- `nana-knowledge query` (explicit search) is used by seats and named in AGENTS.md.
- pi extension: on `before_agent_start` it spawns the hook CLI and injects up to 2,000 characters of top-3 BM25 pointers as a session message. It fails open, times out at ~2 s, dedups per session, skips builder and reviewer roles, and accumulates in the session ("that is the trade").
- Proven on Windows (10-17: "The installed knowledge hook prints a real pull block for a matching prompt there"). The install check's real offline pi turn fails unless the request holds "the knowledge pull".
- Reliability hardened by eight lanes, 10-19 to 11-02: fail-open pins, refresh, unreadable roots, damaged-index recovery, unparseable sources, a frozen-index notice, and busy-lock waits.

**Memory (FEAT-040, 128 rows; FEAT-043, 47 rows; FEAT-041 role context, 43 rows; FEAT-042 anatomy):**
- Making: `nana-memory make|enable|status`. `nana-land merge` starts a detached making run after every land and adds a "memory: started …" line to the land record. A Claude Code SessionEnd hook starts one at session end. Runs are capped, watermarked and synced to a private clone.
- Quality on frozen labels: the rule maker recalled corrections 8 of 46, decisions 119 of 162 and lessons 56 of 56. The model shaper recalled corrections 28 and 26 of 46 and decisions 135 and 147 of 162, at USD 0.99 and 0.44 per run. "Both runs miss the bar."
- Store in use (Mac, counted 11-01/11-02): "47 live records, all low trust, zero events. 13 are saved profile records and 34 are extracted project records (22 decisions, 9 lessons, 3 corrections)": 10,303 characters against a 4,000 push budget.
- Owner profile (`nana-profile init|save|confirm|retract|supersede|show|sync`), with a trust ladder, privacy checks on the remote and refusal under agent roles.
- Curation (`npm run memory:curate -- propose|queue|accept|reject`): the model proposes and only the owner's accept changes the store. "There is no automatic trigger or delivery hook."
- Instruments: outcome meter (`memory:meter*`), replay (`memory:replay plan|screen|run|decide`), scorer, shaper.
- Delivery: the seat memory push (session-start bundle) is planned and partly built (lane A landed). It is held by the owner's 11-02 ruling. Nothing delivers factory records to any agent today.
- Related context work that produced findings: anatomy split 153 of 154 builds. "builders read about ten times more for themselves than they were given (251.5M chars against 23.6M)". Reviewer first turn cut from 52,128 to 28,774 tokens. Builder known-bug digest capped at 6,000 characters. A load log covers every pi launch.

## Current pain and measured costs

- Pull reads: 0 of 238 pointers opened after display, 10-08 to 10-09 (Wilson upper bound 1.59%). In Claude Code seat sessions, 17 of 871 suggested files were opened (~2%, 11-06). The pi seat is unmeasured.
- Context cost: each pi pull adds up to 2,000 characters per fresh prompt, and those stay in the session as user-role turns.
- Size and upkeep: knowledge package ~80 KB of source plus ~170 KB of tests. Memory, profile, curation, meter and replay code ~200 KB plus ~220 KB of tests. Known-bug lines at the parent: FEAT-003 78, FEAT-004 9, FEAT-040 57, FEAT-041 34, FEAT-042 18, FEAT-043 19.
- Pace: about twelve memory lanes landed 10-31 to 11-02, plus four anatomy lanes. Lanes carried long build chains (making-trigger took five builds). O-14 records the owner's frustration with the memory build's pace ("Go lean"). O-15 to O-19 came after he paused nana-pi development for na-na design in the same session; their subject is not always stated. O-7, O-12 and O-13 record his support for the factory, curation and context design.
- Windows and CI: after the SessionEnd hook landed, "main's Windows suite leg failed twice on temp-folder removal" (11-01, urgent fix #306). Making on Windows with an npm-installed Claude Code "failed every call" until a fix lane. Known bugs list unchecked Windows behaviours for detached runs.
- Spend recorded: labelling USD 11.56 (Sonnet) plus 16.50 (Opus). Shaper runs USD 0.99 and 0.44. Curation is capped at $0.50 per call, two calls per run.
- Field signal (outcome meter's first baseline, 11-01): repeated corrections were "too rare to measure in the field". SEAT inference: the factory's stated outcome has no live baseline.

## Constraints

- The owner's 10-09 and 11-06 rulings stand: builders get no automatic pull, and the Claude Code seat's per-prompt lookup is retired. `nana-knowledge query` stays in both.
- Memory is private: "memory store never goes public" (O-9). The repo is public, and issues are public.
- Delivery may not land before the replay result and curation (owner ruling, 11-02).
- OWNER, 2026-10-10T14:43 (owner-messages.tsv): "the main use cases are two, use claude code as the seat or pi directly as the seat with nana-pi, in terminal mode, for both MacOS and Windows".
- Every lane needs requirement rows, tests, review and green CI on three systems. Removal also retires rows, which are never deleted.
- SEAT: owner time is scarce. He answers picks, and plans state "Questions for the owner" ranked by cost.

## Representative user tasks

1. The owner asks the seat about past work ("What have we built so far on memory?", 2026-11-01T15:01). The seat must answer from earlier decisions without asking twice. This is the factory's measured outcome.
2. A builder starts a lane brief in a project and needs the right lessons, precedent, known bugs and caller contracts, and nothing misleading (11-06 builder-context picks).
3. An agent hits an unfamiliar failure and looks up prior encounters on demand (O-17's debug manual).
4. A new agent picks up an existing nana-adopted project consistently from session to session (O-2).
5. While making a decision, the seat or the owner looks for relevant prior research in the indexed wikis and research folders (the pull's origin: 72 unread articles).

## Interfaces (at `89afbe55`)

- `node packages/nana-knowledge/bin/nana-knowledge.ts build [--rebuild] | query "<terms>" [--limit N] [--json] | status | hook`. State lives in `~/.pi/agent/nana-knowledge/` (`sources.json`, `index.db`, `pull.log`, `shown/`).
- `packages/nana-knowledge/extensions/nana-knowledge.ts`: the pi `before_agent_start` pull, registered through root `package.json` `pi.extensions`.
- `packages/nana-pack/bin/nana-land.mjs` (`startMemory` import lines 34-35, land-record line 501-505, `runLand` 544). `packages/nana-pack/lib/memory-start.mjs` (`spawnMemory`). `packages/nana-pack/lib/memory-run.mjs`, `memory-run-config.mjs` (caps, words).
- `packages/nana-setup/claude/hooks/nana-memory-end.mjs` (SessionEnd), wired by `packages/nana-setup/lib/settings.mjs` and checked by the install-check leg "hook memory making" (`install-check-config.mjs`).
- `node packages/nana-pack/bin/nana-memory.mjs enable|make|status`, `nana-profile.mjs init|save|confirm|retract|supersede|show|sync`, `nana-curate.mjs`.
- npm scripts: `memory:make`, `memory:score`, `memory:shape`, `memory:meter`, `memory:meter-score`, `memory:meter-compare`, `memory:replay`, `memory:curate`.
- `packages/nana-setup/claude/hooks/nana-shared-memory.mjs`: the separate Claude auto-memory index printed at seat session start (9,000-character budget).
- Docs: `docs/memory-factory-design-2026-10-31.md`, `docs/requirements-tree.md` (FEAT-003, -004, -040 to -043), `docs/known-bugs/`.

Copies of key files at this state are in `code/` (see `code/INDEX.md`).
