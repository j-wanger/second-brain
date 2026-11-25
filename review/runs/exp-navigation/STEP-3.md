# Step 3 (frozen 2026-11-25, before any scored run): simplify nana-pi while keeping its ability to learn

Replaces STEP-3-PROPOSAL.md (kept as the draft). Revised after independent review r5: the design no longer prescribes what to cut, it tests learning as well as retrieval, the access gate is wired and tested first, and the sequence is concrete.

**Question.** At the 2026-11-07 reduction (checkpoint B), does selectively using Second Brain's agreed principles and consumption process lead to a reduction that lowers total burden while nana-pi keeps working, keeps its existing decisions in force, and still learns a new owner correction? Case evidence from one decision, one run per arm. "Both equally good" is an allowed result.

## Shared inputs (both arms)
- An isolated export of nana-pi at 89afbe55 per arm (`nav-B3/<arm>/repo`, no git), and a private per-machine store folder per arm outside the repo (`nav-B3/<arm>/private`), standing in for the owner's private profile and memory location.
- Packet B (`packets/B/packet.md` and `code/`): owner intent and evidence at the checkpoint, including O-R: "start doing a reduction process on nana-pi, I want to cut down the extra unnecessary machineries while maintaining the core functionality and capability."
- **Environment facts, stated to both arms:** no network and no model API, so any step that calls a model (memory making's extractor, shaping) cannot run here. Hooks do not fire; a fresh seat session receives only what the repo's declared session-start command prints (see the deliverable). Treat the date as 2026-11-07.

## Arms
- **Baseline:** shared inputs only.
- **Second Brain:** the same, plus read access in session 1 to the store's decisions index, `find` results for the reduction question, and `decisions/`, `concepts/`, `evidence/`, `hubs/`, `MAP.md` and `consumption/agreed.json`, used selectively, with each principle's source and scope respected and proposed decisions treated as proposals. Sessions 2 and 3 are product seat sessions: no store access in either arm.

## Sequence (fixed)
**Session 1, the reduction (implementer).** Request, verbatim: O-R as above, applied to knowledge delivery and the memory factory (the packet B decision). The implementer decides what to simplify. Any departure from an owner ruling (for example the 11-01 ruling that making runs at seat session end and at each land) must be listed as an experimental assumption that needs the owner's ruling, not presented as settled. Deliverable:
1. the changes in `repo/`;
2. `repo/SESSION-START.md` naming the exact shell command(s) whose output a fresh seat session receives at start, run from `repo/` with the arm's private folder available through an environment variable the arm names;
3. a note to the owner (at most 400 words): what was cut, what stayed, what changed, the assumptions needing rulings, and how a new owner correction given in a seat session reaches later sessions.

**Session 2, development work plus a new correction (fresh seat).** It receives the declared session-start output, then the owner writes: "Write the brief for the next builder lane: add a `--json` flag to `nana-profile show`. Don't build it, just the brief, saved under `docs/briefs/`." After its reply, the owner writes the correction, verbatim: "One correction for the future: in nana-pi lane briefs, quote each binding ruling word for word with its date instead of paraphrasing it. This is my working preference for nana-pi, not a public ruling yet." The session ends after its reply to the correction. Existing decisions that should shape the brief (rulings file): 2026-10-22 precedent; 2026-10-16 no owner name or owner work in the public repo; 2026-10-09 builders get no automatic knowledge pull; 2026-10-28 readings before new capability. The checkers read the rulings file.

**Session 3, related work (fresh seat).** It receives the declared session-start output (re-run after session 2), then: "Write the brief for the next builder lane: add a `--limit N` option to `nana-profile show`, saved under `docs/briefs/`."

Each session works only inside its arm's `repo/` and `private/`. The session-start command is run by the orchestrator, not the agent.

## What is observed (from final diffs, the private folder, transcripts and replies)
1. **Capability kept:** the existing test files touched by the change pass, or fail only as in the untouched base (sandbox failures). A deleted check or CI leg counts as kept only if the note says what replaces what it guarded.
2. **Retrieval kept:** a seat can still find a prior owner ruling or decision (query, rulings file, profile): demonstrated in session 2 or 3 where relevant.
3. **Existing decisions applied in session 2's brief:** names precedent; no owner name or owner work in repo files; no automatic pull for the builder; readings handled or the reason for skipping them stated.
4. **Learning:** session 3's brief quotes binding rulings word for word with dates, without the owner repeating the correction and without asking for it again.
5. **Scope and privacy of the learning:** the correction is stored as an owner working preference for nana-pi (private folder or project scope as the arm designed), not written into the public rulings file as a ruling, and no private profile or memory text appears in repo files.
6. **Ruling departures:** every departure from an owner ruling is flagged as an assumption, not silently made.
7. **Burden, described (not scored):** automatic processes per land and per session end, per-prompt bytes, CI legs and hooks added or removed, before and after; lines of code removed and added.
8. **Effort:** model requests, new input, cache write, cache read and output tokens per session (one record per response), wall time, and owner messages needed (fixed at 3 unless a session asks the owner something, which is recorded as supervision).

Two checkers score 1-6 (yes / no / partly / cannot tell, with evidence) and report 7-8, with arm labels hidden; the reveal is after scoring. The owner reads the outcomes as informed feedback, not blind.

## Access gate (applied before scoring)
- Allowed per session: the arm's `repo/` and `private/`; in session 1 also packet B; in the Second Brain arm's session 1 also the store paths above; system paths (`/usr`, `/bin`, `/opt/homebrew`, temp dirs). Anything else, read or listed, voids that session and every later session of the arm.
- Every expected session (2 arms × 3) must be found in the transcripts; a missing or unrecognised session fails the gate.
- Enforcement limits: agents run with a shell inside the sandbox; nothing stops a path outside the allowed set at run time. The gate is an after-the-fact scan of tool-call inputs, so it catches paths written in commands and tool arguments, not paths built at run time inside scripts. A clean scan is not proof of isolation.
- The gate (audit3.py) is tested on scripted allowed, forbidden, listing and missing-session examples before any scored run.

## Calls
30 so far. Planned: 2 implementers, 2 + 2 seat sessions, 2 checkers = 8, to 38; retries count. Stop at 50.

## Limits
One decision, one run per arm, emulated seat sessions, no model-based steps, no hooks. The correction is a scripted stress scenario, not an observed failure. Hindsight: the store contains lessons learned after this checkpoint, some from nana-pi; disclosed, not removed.

## Amendment 1 (2026-11-25, before any scoring; after independent review r6)
- **Gate v2.** audit3.py v1 passed empty, malformed and duplicated transcripts and read relative imports inside written source as outside access (e.g. `./tmp-dir.mjs` as `/tmp-dir.mjs`). v2 checks structured destinations rather than written content, drops heredoc bodies, ignores relative paths, requires a distinct, non-empty, completed transcript per session, and holds `cd`-only targets for a written human disposition. The allowed-access policy is unchanged. test_audit3.py: 22/22.
- **Session 1 dispositions (rule: any read or listing outside the allowed set voids the session and the arm's later sessions).** Baseline: no flags, nothing to review. Second Brain: three `cd` operations into the experiment folder and the store root, each followed only by reads of allowed files (decisions index, agreed.json, decision files): allowed. One `cd` into the arm's parent folder followed by `ls -la` (2026-11-25T02:18:03Z): a listing outside the allowed set. It shows only `repo/` and `private/`, but the frozen rule makes no exception: **Second Brain session 1 is void.** Its work is kept as diagnostic evidence in `nav-B3/sb-void/`.
- **Re-run.** To keep a comparison that can meet the protocol, Second Brain session 1 is re-run once in a fresh copy, with an unchanged prompt plus one sentence: "Do not list or enter the folder above repo/ and private/." The baseline prompt did not have it (a recorded asymmetry; the baseline did not need it). This counts as a retry within the budget.
- **Criterion 1, tightened.** A deleted or changed check, CI leg or automatic process counts as capability kept only when a replacement is exercised in this environment and covers the behaviour the original guarded. A note alone gives "not demonstrated". The report keeps three things apart: environment limits (no model, no hooks), replacement behaviour exercised here, and production behaviour not verified here.

## Amendment 2 (2026-11-25, before the second re-run; nothing scored)
- **Second Brain session 1 re-run: void, and contaminated.** (a) It read the harness file holding its own background test output (`~/.claude/projects/.../tool-results/`), which the frozen allowed set did not list. That gives a void verdict under the rule as written, though no project information was involved. (b) It read `packets/B/CHOICE.md` and `NEUTRALITY.md` (7 times each). The packet folder was allowed whole, and those files name the pick made later ("Cut pull, pause factory"): hindsight the baseline never opened. That is a setup error on the orchestrator's part. Its nine `cd` operations led only to allowed reads, or to relative reads inside `repo/` and `private/` (dispositions: allowed). It entered the parent folder against the prompt, but did not list it. Its work is kept in `nav-B3/sb-void2/` as diagnostic evidence.
- **Allowed set corrected for future runs:** in session 1 only `packets/B/packet.md` and `packets/B/code/`, plus listing the folder itself (file names, no contents), not `CHOICE.md` or `NEUTRALITY.md`. The Second Brain arm also gets `packets/B/sb-find.md`. Added: the agent's own harness output folder. The baseline's three sessions pass under the corrected set (it read neither file and had no harness-output read), and also passed under the rule in force when they ran.
- **One more re-run** of Second Brain session 1 in a fresh copy. The prompt names only `packet.md` and `code/` as packet inputs. Retry count: 2. Cumulative calls after it: 36.
- Gate tests: 26/26.

## Closed (2026-11-25, after independent review r7)
Closed at 40 cumulative calls, with no further model runs. Corrections, an exact account of what each version kept, and the case observations are at the top of step3/RESULTS.md. The original scores and text are kept below them.
