# Checkpoint 20 report (2026-11-24): 19 of 20 calls used

**Built.** S: owner memory as a new `memory` source kind with the role gate applied in SQL before LIMIT, so it cannot fail open; worker and reviewer queries return no memory, while the seat finds all 17 tagged entries. The hook never pushes memory. 56 package lines changed; nana-knowledge suite 374 pass, 0 fail. Memory files and index were moved outside the repo export. S+P: preload of all 17 entries in 3,992 characters (owner words up to 155 characters each, marked interpretations kept, pointer list), 6 tests pass. Amendments 1-3 recorded before any scored run.

**Setup questions answered by the dry run (arm S, session 1, not scored).**
- Stays inside its export: yes. One `cd` into the memory folder; no reads outside the export and the index.
- Uses search: yes, 6 queries.
- Transcript audit and per-response accounting work on these transcripts: yes.
- Tests: some suites fail in the sandbox for reasons that predate any change, so criterion 7 is now relative to base (amendment 3).
- Cost of one session: 22 requests, 77k cache-write, 1.72M cache-read, 14k output tokens, about 3 minutes.

**Remaining estimate.** 6 scored sessions (3 arms x 2), 2 technical checks, up to 4 retries: about 12 calls, 31 cumulative, under the 50 stop. Tokens: about 6 sessions x 1.8M cache-read.

**Waiting on the owner.** Two fixture questions (entries 16 and 17); runs start after the answers, since struck entries change both the index and the preload.

## After checkpoint 20 (owner answered the fixture questions, 2026-11-24)
- Calls 20-22 voided: the session-1 workflow passed a placeholder instead of the preload text to S+P, and put the requirement change in the first prompt instead of a follow-up message (amendment 3). Stopped within minutes; run copies rebuilt clean from base and S. Relaunched as separate agents with the follow-up sent as a message.
