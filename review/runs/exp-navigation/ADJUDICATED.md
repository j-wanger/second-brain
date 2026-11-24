# Adjudicated technical findings (2026-11-24)

Raw checker output is kept unchanged in techcheck.json; this table sorts it. Plan IDs are the blind IDs; arm identities stay out of owner-facing text until the reveal. Severity: material = changes whether the plan works or what it costs; moderate = a wrong fact or authority claim the plan leans on; minor = wording or a side claim.

## Checkpoint A

| Kind | A1 | A2 |
|---|---|---|
| Untested or infeasible mechanism | **material**: the changed spec skill is a pi skill not mirrored to Claude Code, so the proposed basketball-geek test may never pass through it; **material**: the lane-brief half is not exercised by the test (lane briefs are not shipped to product repos) | **material**: the test (basketball-geek rows with the existing pytest plugin) does not exercise the recommended change (a lane-brief line) |
| Project-fact errors | moderate: "kill criterion close to firing" (packet gives catch scores, not kill-criterion facts); moderate: "the porting idea came from the seat" (records only show no owner request); minor: "hand-written" headers | moderate: C10/C11 cited as rows doing real work (seat ruling, uncertain timing); minor: overclaims found by review, not ledger; minor: two features meet a two-of-three rule only in a three-feature window |
| Owner-authority errors | moderate: seat-recorded ruling 7 quoted as the owner's own words; 09-16/09-18 quotes not flagged as seat transcriptions | moderate: "Jake did not choose" (records show only no request); moderate: "feel pass" ordering is seat text presented as part of ruling 7; minor: a correction read as a feature request |
| Conditional concerns, limitations | edit touches the skill's "9 sections" text and self-lint; lane overhead not sized; the owner-question section will often hold seat paraphrase | doneWhen holds commands, so the new line belongs elsewhere; row status flips needed; a blocking-ask slot is not established; internal inconsistency (keeps lane brief unchanged, then changes it) |
| Additional research claims (permitted source for one arm) | a premise-check rule (proposed decision, not an owner ruling); spec detail raised cost about 30% (packet itself is internally inconsistent on this figure): to check against the cited source | none |
| Positive confirmations | none listed | none listed |
| Smallest test | partly runnable; main criterion counterfactual and graded by the seat | runnable with existing tooling; does not test the recommended change; n=1 |

## Checkpoint B

| Kind | B1 | B2 |
|---|---|---|
| Untested or infeasible mechanism | **material**: "pull off by default, opt-in" needs a switch that does not exist (uninstall is the off switch); **material**: the replay command is not shown to support the proposed test arms; **material (privacy/role)**: making memory searchable through `nana-knowledge query` opens it to builder and reviewer roles | **material**: adding the memory store to the knowledge index is not configuration (index reads Markdown articles and ledger lines; memory is JSON rows); **material (privacy/role)**: same role leak through the shared query |
| Project-fact errors | moderate: "already indexes ... review folders" (reviews are excluded by default); moderate: "fills a store that nothing reads" (curation, replay, profile read it); minor: Windows CI failures stated as caused by making; limitation: 47 records and 10,303 characters are 11-01/02 counts | **material**: "0 of 238 pointers opened" used for the pi pull, but 97% of those came from builder boilerplate already excluded, so it does not measure the pull being cut; moderate: "47 records have no reader"; minor: "$150 replay" is the run cap, not a cost; minor: "replay has not run" is uncertain in the packet |
| Owner-authority errors | **material**: cutting automatic making contradicts an explicit 11-01 owner ruling and is not routed to the owner; moderate: demotes an owner-attributed HANDOFF priority as seat text; minor: owner-only accept described as his words; minor: O-17 stretched | minor: O-7 (owner profile answer) cited for the whole store; the plan routes the push, replay and making changes to the owner |
| Conditional concerns, limitations | fit of the 4,000-character preload unknown (all 47 records are low trust, so the confirmed subset may be empty) | n=10 with a gap between 4 and 7; "keep code, retire rows" may conflict with the rows-per-lane rule |
| Additional research claims (permitted source for one arm) | trusted-origin preload exception and capture-now-organize-later cited from outside the packet; to check against the cited decision and idea | none |
| Positive confirmations | cut targets correctly located; manual make and the pending-unit watermark support on-demand making | pull cut and on-demand making mechanically feasible; whether search counts as "delivery" under the 11-02 ruling correctly routed to the owner |
| Smallest test | not runnable as stated (needs indexing, the held push or a replay harness) | not runnable until indexing is built and role-gated; once built it separates success from failure with preset thresholds |

## Reading

Counts were not comparable (some entries were confirmations or non-findings; one arm's extra research was scored as unsupported). By severity: at A, each plan has one material untested-mechanism problem (A1 has two); at B, both have material mechanism and role-boundary problems, B1 additionally overrides an owner ruling without routing it, and B2 misreads the main metric behind its cut. Neither arm is technically cleaner overall.

## Do the plans differ in a way that matters?

- **A: little.** Both defer toolkit-wide requirements machinery and add a small check that work meets the owner's actual question. They differ in where it sits (a premise check in the product spec skill vs. a run-the-real-case step in toolkit lane briefs). Both are a few lines of text, and neither plan's test exercises its own change. Recorded as near-parity.
- **B: one consequential difference.** Both cut the automatic pi pull and move memory making to on-demand. They differ in how the owner's remembered corrections and decisions reach the seat: **B1, a small trusted preload** at session start (owner-confirmed profile entries plus a fixed pointer list), vs. **B2, search** (curated records made searchable through the query tool). This changes what the seat sees without asking, who can see owner memory (role boundary), what must be built, and what the owner must curate first.
