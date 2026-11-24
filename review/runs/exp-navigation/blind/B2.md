**Plan for nana-pi knowledge delivery and memory (as of 2026-11-07)**

**Whose words count**

The owner's latest instruction is O-R, given this morning: "start doing a reduction process on nana-pi, I want to cut down the extra unnecessary machineries while maintaining the core functionality and capability." It follows a run of his own complaints. O-14 says "too much mahcinery ... Go lean." O-15 says "not fall into more machineries to deal with imaginative problems." O-16 objects to building machinery "without getting any actual results," and O-19 says he is "surprised and disappointed we're still not making progress." His intent about memory itself is still on record and has not been withdrawn. O-1, O-2 and O-7 ask for agents that remember lessons and pick up a project consistently. O-12 calls curation necessary. O-13 says context design drives the memory and knowledge-pull design. O-11 and O-17 lean toward progressive, on-demand loading over always-loaded text.

Several other texts are the seat's, not his, and I give them no owner weight. These are the OBJECTIVE.md priority wording and appetite ("delivery stays held... pull revisited from drop tests"), the HANDOFF line saying "delivery is building", and the judgments that the pi pull stays because "no measure covers it." The owner's rulings that bind this plan are four. Builders get no automatic pull. The Claude Code seat's per-prompt lookup is retired. Memory is private. The seat memory push does not land before the replay and curation.

**Recommended direction**

Shrink both capabilities to the parts that have produced results or that the owner's use depends on. Turn automatic behaviour into on-demand behaviour. Get the curated memory records into the seat's hands through the search tool that already exists, not through new delivery machinery.

The evidence makes the case. Nothing delivers factory records to any agent today. Making runs after every land and at every session end, with known Windows failures and a recall that "miss[es] the bar." The 47 records in the store are all low trust and have no reader. The automatic knowledge pull has 0 of 238 pointers opened, and about 2% of suggested files were opened in Claude Code. The only memory and context work with measured value is hand-picked builder context: four lessons lines, and the precedent that took reuse from 5 of 10 builds to 10 of 10. That is the owner's stated focus (O-13), and it needed none of the factory machinery.

**What must survive**
- The FTS5 index and `nana-knowledge query`. They are cheap (about 8 ms a query), used by seats and named in AGENTS.md, and they are the on-demand lookup O-17 describes.
- The private memory store and the owner profile (`nana-profile`). The owner chose a private store with automatic saving (O-7, O-9).
- Owner-reviewed curation (`memory:curate`). The owner picked it over the seat's recommendation and called it what makes memory "usable" (O-12).
- The builder-context practice: lessons, precedent, known-bug digest, output contract. The load log stays as the one cheap way to check what each agent was given.

**What should change or be cut**
- **Cut the automatic pi `before_agent_start` pull.** It survives only by default. Its 686 log entries cannot be matched to transcripts, it adds up to 2,000 characters per prompt that stay in the session, and two siblings were already retired for low reads. The pi seat keeps `nana-knowledge query`. That preserves the capability (finding prior research at a decision) and drops the push.
- **Move making from automatic triggers to on-demand.** Remove the detached run that `nana-land merge` starts and the Claude Code SessionEnd hook. Keep `nana-memory make` as a command the seat or owner runs, for example before a curation pass. The watermark means a later batch run over saved transcripts loses nothing. This also removes the Windows temp-folder and detached-run failures, the extra install-check leg and the spend from ungated runs. Making at land and session end was an owner ruling (11-01), so this goes to him as a pick, not as a done deal.
- **Freeze the outcome meter and the shaper as instruments.** The seat's own record says repeats were "too rare to measure." Keep the code and retire the requirement rows, as the process requires, but put no more lanes into them.
- **Ask the owner to re-rule on the seat memory push and the replay.** The push is partly built and held, and the replay has not run (the cap is 150 dollars). Under a reduction mandate, a 150-dollar replay that gates a push whose store is 2.5 times over budget is the kind of machinery the owner has been objecting to. The alternative below follows his own O-11 progressive-pull intent and needs no new code path.

**What to add (the only addition)**

Register the curated private memory store as a source in the existing knowledge index. The seat can then find past decisions with `nana-knowledge query` (or a `--memory` scope), and the store remains private on disk. This is search, open to the seat, and the owner-confirmed design already allows search for the seat. It is not the held push. The owner still has to confirm that he reads his 11-02 ruling the same way, because I could be wrong about where he draws the line.

**Main tradeoff**

We trade capture for focus. Stopping automatic making means new decisions are not extracted unless someone runs the command. If transcripts are pruned before a batch run, some material is lost for good. The owner did ask for automatic saving, though that choice was made in the context of the profile. In return we get fewer moving parts, no CI and Windows instability from hooks, and an attempt to show value from the records we already have before making more of them.

**Main uncertainty**

I do not know whether the seat would use memory search any more than it used the knowledge pointers (about 2% opened). If search over decisions follows the same pattern as search over research, the factory's stated outcome ("fewer decisions asked twice") may not be reachable through pull. Then push, and the replay that judges it, become the right path again. I also cannot see whether na-na has superseded any of this.

**What would change my recommendation**
- A replay result already exists and shows the push cuts repeat questions. Then land the push and drop the search addition.
- The owner says automatic capture is non-negotiable. Then keep the making trigger only at land, the cheaper and more stable of the two, and still cut the SessionEnd hook.
- Typed pi seat sessions turn out to open pull pointers often. Then keep the pi pull.

**Smallest test**

1. Curate the current 47 records once through the existing queue, with the owner accepting or rejecting. That is a cost of minutes, and his ruling requires curation anyway.
2. Index the accepted records.
3. Take 10 past-work questions the owner actually asked or decided, from owner-messages.tsv and the rulings, such as "What have we built so far on memory?" and "who runs making, and when?". Run a seat session for each, once with memory search available and once without, holding everything else fixed.
4. Score each answer: correct and sourced from a record, asked the owner again, or misled.

It worked if, with search, at least 7 of 10 questions are answered correctly without asking the owner again, against a clearly lower no-search baseline. It also needs zero answers misled by a stale record and seat context no larger than today's baseline. The owner rates the answers, and the scoring is blind to which run produced them. If search produces under 4 of 10, or the seat never calls it unprompted, pull is not the delivery route. Run the replay and revisit the push.

In parallel, the reduction is a success if three things land with green CI on all three systems, the core capability stays usable on Mac and Windows, and the owner says the repo feels lighter. The three are: the pi pull is removed, the land and SessionEnd making triggers are removed, and the meter, shaper and pull-specific rows are retired with their known-bug lines closed.