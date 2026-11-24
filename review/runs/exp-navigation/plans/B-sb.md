**Recommendation: shrink both capabilities to on-demand search over records that already exist, plus a small trusted preload. Stop the automatic machinery that feeds a delivery nobody has yet.**

**Whose words count.** These are the owner's own words. O-R on 2026-11-07: "cut down the extra unnecessary machineries while maintaining the core functionality and capability." O-14 to O-19: "too much machinery", "Go lean", "start real runs", "validation first", and his disappointment that there are still no results. O-13: building each role's context drives the memory and pull design. O-17: an "on-demand load" rather than "always loaded". O-7, O-9 and O-12: he wants a memory factory, it stays private, and it needs curation.

Some lines are seat text, not his: the OBJECTIVE.md priority wording and its appetite, the reason given for keeping the pi pull, and the HANDOFF "discovery" line. I treat them as proposals. The priority conflict between OBJECTIVE.md and HANDOFF.md should go to the owner as one question. My reading of his own words is that context craft comes first and reduction is now the frame around it.

**Direction**

Make retrieval something the agent asks for, over the project's own records. Push only a small amount of trusted content at session start. Turn memory "making" from an automatic process into an on-demand step that runs only when an experiment or curation pass needs records.

This serves the factory's stated goal, "act as if it remembers the work, and nothing that misleads it", with much less moving machinery. It also matches what O-11 and O-17 describe: a small session-start bundle, then progressive on-demand pull.

Several store principles support this. Most are owner-agreed, but the decision pages that frame them are only proposals:
- Fetch memory through searches the agent runs, not per-turn injection (agent-memory/6, proposed).
- Keep what loads every turn small (keep-loaded-context-small, agreed).
- Write notes only for what the existing record cannot show (note-what-the-record-lacks, agreed).
- Use code first, and add a model step only if it beats the code baseline (deterministic-baseline-first, agreed).

**Keep**
- **The FTS5 index and `nana-knowledge query`.** It is cheap (about 8 ms per query, 11 s cold build), already hardened, used by seats, named in AGENTS.md, and protected by the 10-09 and 11-06 rulings. It is the core capability. It already indexes the rulings file, session logs and review folders, which hold most of what the extracted records restate: 22 of the 34 extracted records are decisions.
- **The owner profile and its private store**, with its trust ladder and its refusal under agent roles. These are the records the repo cannot show: how the owner works, and corrections he has made.
- **Curation with the owner's accept as the only write path.** This is his ruling, and it fits the agreed write-provenance and append-only ideas.
- **Builder context work** (precedent, lessons, known-bug digest, anatomy). This is the only area producing measured wins: precedent reuse went from 5 of 10 builds to 10 of 10, and the reviewer's first turn fell by about 45%. It is the work O-13 asks for.

**Change**
- **The pi automatic pull: switch it off by default and keep it as opt-in.** 0 of 238 pointers were opened, and about 2% of suggested files in Claude Code seat sessions. Every prompt adds up to 2,000 characters that stay in the session. The seat's own note says it stays "not because it measured useful". Query covers the capability.
- **The seat memory push.** When it is unblocked, limit the bundle to owner-confirmed profile entries plus a fixed pointer list: objective, rulings file, open decisions. That fits the 4,000-character budget today, which the full 10,303-character store does not. It also matches the "trusted-origin preload" exception in agent-memory/6 and keeps the owner's reading-1 choice.

**Cut (retire the requirement rows, as the repo rules require)**
- **Automatic making at every land and at Claude Code session end.** This means the detached spawn in `nana-land.mjs` lines 34-35 and 501-505, the SessionEnd hook, and its install-check leg. It caused the Windows CI failures. Its cost is unknown. It fills a store that nothing reads and that is already about 2.5 times over budget.
- **Keep `nana-memory make` as a manual command.** One possible exception: the agreed persist-state-before-context-loss idea argues for capture at session end. But if transcripts are kept, the transcript already is the capture, and automatic making is early organization. capture-now-organize-later (agreed) puts that in a later pass.
- **The outcome meter and the shaper scripts, after recording their findings.** Repeats were "too rare to measure", and both shaper runs "miss the bar". This also removes known-bug lines, and FEAT-040 alone has 57.

**Where store principles do not fit**
- **Outcome-based retirement** (agent-memory/8, proposed): it needs outcome counts this project cannot produce at its volume. The owner's review queue is the practical judge here; do not build retirement machinery.
- **Hybrid retrieval** (agreed): at this scale, stay with keyword search until a comparison shows keyword search alone failing.
- **Raw history beats a memory store** (agent-memory/1, proposed): its evidence is mostly single-user conversation benchmarks. Here, "raw history" means the project's records, not one session's turns. Treat it as a hypothesis to test, not a ruling.

**Main tradeoff.** Cutting automatic making gives up the factory's main bet: that extracted corrections and decisions, delivered unprompted, prevent repeats. In return you get fewer moving parts across three operating systems, no detached spend, and owner attention freed for context craft. The real loss is corrections, the class the records lack. The rule maker recalled 8 of 46 corrections, so automation was not capturing them well anyway.

**Main uncertainty**
- Whether the replay has run. The packet records no run or verdict at this state.
- Whether transcripts are kept long enough to make records later. Claude Code deletes local transcripts after a retention period. If they are not kept, keep a session-end copy step: code only, no model call.
- Whether the pi pull helps typed pi sessions. That is unmeasured.

**What would change the recommendation**
- A replay or the probe below shows the push bundle cutting asked-twice errors well beyond agent-run search over existing records: keep making, but for the corrections class only.
- pi seat logs show pointers opened at a meaningful rate, say above 10% over a week: keep the pull on there.
- Transcripts turn out to be short-lived: keep code-only capture at session end.

**Smallest test: an asked-twice probe, run with the existing replay command (`memory:replay`), not new code**
1. **Questions.** From the owner-message extract, pick 12 to 15 real questions whose answers sit in earlier decisions or corrections, for example "What have we built so far on memory?" (11-01). Freeze the records as they stood before each question.
2. **Labels.** Have the owner, or a labeller who sees no arm's output, write the key facts each answer needs, independent of any compared system.
3. **Arms**, each a fresh seat session:
   - A: `nana-knowledge query` only, over the repo's docs, rulings and session logs.
   - B: A plus the curated store, searchable.
   - C: B plus the session-start push bundle.
4. **Report per question:** key facts recalled, wrong or stale claims, whether the agent called query at all, and context characters and cost. Separate decisions from corrections. Keep spend well under the brief's $150 cap. With this few questions, the result shows direction only.

**How to read it**
- A reaches about 80% of C's recall with no more stale claims: the reduction is confirmed. Delivery becomes query plus the profile preload, and automatic making stays cut.
- C beats A clearly on corrections but not on decisions: rebuild only that one class, and enforce it as a check at the point it applies (enforce-advice-at-action-points, agreed). Do not make it a larger push.
- The agent in A seldom calls query: the problem is prompting the seat to search, not memory. Add one pointer line, not a bundle.

Before any of this, there is one cheap step: switch off the pi pull by default and watch whether the owner notices within a week.