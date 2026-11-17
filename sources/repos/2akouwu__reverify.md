---
repo: 2akouwu__reverify
url: https://github.com/2akouwu/reverify
commit: f32ea84ccd6bb2aff90eca711ccfdbf04e6b8923
studied: 2026-11-16
files_read: [README.md, BENCHMARK.md, benchmarks/README.md, EXAMPLE.md, CHANGELOG.md, ROADMAP.md, reverify/verifier.py, reverify/agent.py, reverify/ledger.py, reverify/rollover.py, reverify/rollover_harness.py, reverify/mcp_server.py]
---
Reverify is a binary reverse-engineering toolkit and MCP server where a model proposes claims and deterministic tools return VERIFIED/REFUTED/INCONCLUSIVE with evidence; it also ships a ledger of verified state and a "rollover" harness that replaces context compaction with file hand-offs and fresh sessions.

## Items

### 1. idea: Let the model propose and a deterministic tool judge: a claim only becomes a fact once checked against the artifact, and refutations come back with the real evidence so the model can correct.
file: `README.md`
> function does, and says it like fact. Reverify makes a deterministic tool the judge — the model
> proposes a claim, the tool checks it against the actual artifact, and it comes back **VERIFIED /
> REFUTED with evidence**. The model never gets to assert a fact on its own.

### 2. technique: Anti-gaming score for a verified claim set: claims restating the shown fact sheet, duplicates, self-referential code and echoes of prior tool output get zero weight; "grounded" requires nothing refuted and total weight >= min_information (default 1.0).
file: `reverify/verifier.py`
> "All claims verified" is easy to reach by asserting trivia — the file starts
> with ``MZ``, ``.text`` exists — so a verified set is also **weighted by how much
> it says**. Each result carries a ``weight``: zero for claims derivable from the
> fact sheet the model was shown, for self-referential claims (inline code/data
> that does not occur in the binary), for duplicates, and for echoes of the tool's
> own previous output; otherwise a surprisal tier by claim kind and specificity.
file: `README.md`
> is refuted *and* the verified weight reaches `--min-information` (default 1.0). This follows

### 3. finding: A blind textbook-prologue prior was wrong on 69/71 Windows binaries (97%); the verifier accepted 0 wrong claims (95% upper bound 5.1%) and the loop reached the true bytes on 71/71 after one feedback round.
file: `BENCHMARK.md`
> binaries tested                 : 71  (inconclusive, not counted: 0)
> prior wrong (hallucination rate): 69/71 = 97%
> false VERIFIED (must be 0)       : 0   (95% upper bound on the rate: 5.1%)
> true bytes after 1 feedback round: 71/71 = 100%
file: `BENCHMARK.md`
> - "Prior wrong" is specific to **entry-point** prologues, which are CRT/DLL startup stubs
>   with characteristic non-textbook shapes. Random internal functions would give a different
>   rate; this is one clean probe of one well-known prior, not a survey of all hallucinations.
limits: the prior is a fixed textbook answer applied blind, not a live model; entry points only; "0 of N" read as an upper bound; round-2 success restates what the tool reported ("it is not the model independently reasoning"); reverify 0.10.0, Python 3.14, capstone + lief, one reference run plus CI runs.

### 4. finding: Measured as a classifier, the verifier gave 0 false VERIFIED of 475 known-false claims on Windows binaries (95% upper bound 0.8%), and 0 of 2,007 pooled across four platforms (about 0.2%), with 0 known-true claims missed.
file: `BENCHMARK.md`
> **0 false VERIFIED of 475 known-false claims** (95% upper bound 0.8%), 0 missed known-true
> claims.
file: `BENCHMARK.md`
> Pooled with the reference run: **0 false VERIFIED of 2,007 known-false claims** across four
> platforms (95% upper bound about 0.2%).
limits: known-false claims are controlled mutations built by the benchmark; `function_at` false claims were "unknown" without an analysis engine; author-run plus CI runs on GitHub-hosted runners.

### 5. technique: Durable ledger of only tool-verified, observed, proved and refuted facts, keyed by artifact hash and written every round; refutations are shown as KNOWN FALSE so a fresh context does not re-propose them; free-text notes are never stored.
file: `reverify/ledger.py`
> the only things that matter are what the deterministic tools verified,
> observed or proved — and what they refuted. Everything else (the model's prose,
> its unverified guesses) was never trusted, so discarding it loses nothing.
file: `reverify/ledger.py`
> continues from the same grounded position — lossless *by construction*, not by
> summary. Refutations are kept too, so a fresh context does not re-propose the
> same wrong prior (the negative memory a summary usually drops).
file: `reverify/ledger.py`
>             lines.append("KNOWN FALSE (already refuted; do not propose again):")

### 6. technique: Bounded context view of unbounded state: most recent facts with proof-tier facts pinned, a one-line index injected lazily, and a deterministic trim ladder that shrinks only the shown fact sheet while scoring still uses the full sheet.
file: `reverify/ledger.py`
> - **in context**: a bounded projection (``established(max_facts)``) — most
>   recent facts, with proof-grade facts pinned so they are never paged out.
>   The hand-off itself is lazy: by default only a one-line index per binary is
>   injected and the facts are pulled on demand, so recovering state never
>   costs a large slice of the fresh context.
file: `reverify/agent.py`
>     Deterministic ladder, most redundant material first (long import lists,
>     strings, old observed values). Only the view is trimmed: the caller keeps
>     scoring against the full sheet, so hiding a fact can never make restating it
>     profitable, and everything trimmed stays observable through the tools.

### 7. technique: Rollover instead of compaction: at a 200k-token threshold a stop hook blocks once and has the model write a fixed-shape UNVERIFIED hand-off file; a receipt is issued only if the file was really rewritten (fail closed, re-arm 100k higher), then a fresh session opens with the user's verbatim first and latest messages.
file: `reverify/rollover_harness.py`
> 1. **Guard.** At the harness's "agent finished a turn" hook the guard measures the live
>    context from the transcript. At the threshold - or when the model itself asked with
>    ``reverify rollover request`` - it blocks that stop once and asks the model to write the
>    hand-off *file* (fixed sections, labelled UNVERIFIED) and its memory index.
> 2. **Receipt, fail closed.** On the next stop the guard checks that the file was really
>    rewritten and is well-formed; only then does it write a receipt carrying the transcript's
>    SHA-256 and the user's verbatim first and latest messages. Otherwise nothing happens and
>    the guard re-arms further up.
file: `reverify/rollover_harness.py`
> DEFAULT_THRESHOLD = 200_000
> DEFAULT_STEP = 100_000
file: `reverify/rollover_harness.py`
> Everything is stdlib; every hook path fails open (exit 0, silent); every rollover path fails
> closed. Decisions are appended to ``<state dir>/events.jsonl``.

### 8. technique: Drift-triggered session reset: the orchestrator rolls over to a fresh session when restatements (trivial, echoed, already known) make up at least 0.75 of claims over the last 4 turns; the hand-off labels model-written notes unverified and facts come only from the ledger.
file: `reverify/rollover.py`
>     usage); ``drift_window``/``drift_ratio``: roll over when, over the last N judged
>     turns, restatements (trivial + echoed + known) make up at least this share of claims.
file: `reverify/rollover.py`
>         drift_window: int = 4,
>         drift_ratio: float = 0.75,
file: `reverify/rollover.py`
>         lines = ["HAND-OFF from your previous session (written by you; UNVERIFIED unless it also appears in ESTABLISHED):"]

### 9. finding: One orchestrated run with the Claude Agent SDK driver over 2 sessions x 4 turns produced 15 grounded facts, 2 refuted guesses and 0 false accepts, with session 2 starting from the ledger rather than a summary.
file: `README.md`
> A real run with the Claude Agent SDK driver on `msimg32.dll` (2 sessions × 4 turns, no API
> key): 15 grounded facts across the rollover — the real entry-point instructions, the machine
> type, header pointers read through typed observes — 2 guessed call-stub patterns refuted, 0
> false accepts, and the second session started from the ledger, not from a summary
limits: one run on one binary; model version not stated.

### 10. finding: With native compaction disabled and nothing able to end the session, one Claude Code session grew to 909k tokens before its owner noticed.
file: `README.md`
>   written and nothing follows it: with native compaction off the conversation has no ceiling (one
>   measured session reached 909k tokens before its owner noticed). `reverify rollover doctor` now
limits: a single observed session.
