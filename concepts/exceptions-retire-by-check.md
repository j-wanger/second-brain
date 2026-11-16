---
name: Every exception entry carries a retirement check
aliases: [known-flake list pruning, skip list staleness, forced retirement]
kind: process
parent: note-is-a-bet
io: {input: "an exception list (known flakes, known failures, skipped tests, rules)", operation: "state with each entry the condition that retires it, and have code check that condition", output: "a list that shrinks when entries stop holding"}
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: checks-judged-by-action, type: overlaps, why: "shared: checked retirement of list entries; differs: that idea retires checks by their measured rate of unacted findings"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: an aid or exception is removed once the failure it answers stops; differs: this covers any exception list, and the exit is checked by code"}
---
An exception list (known flakes, skipped tests, rules) states for each entry when it retires, and code checks that condition. Entries with no checked exit go stale unseen and keep hiding what they cover.

## Implementations
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's skip list header warns an entry removes a whole file and goes stale invisibly; the known-flake list is pruned by a stated rule
- notes/items/gh-jsdom-jsdom.md: a conformance suite's ledger gives each expected non-pass a reason, and a test that passes while marked fail is reported as an error, so the ledger cannot go stale silently
- notes/items/gh-nodejs-reliability.md: a flaky test unfixed for a month gets a FLAKY entry in a status file, so its failure reports as TODO and the build passes; 25 entries, no retirement check described (the case to avoid)
- notes/items/gh-mizchi-mutator.md: mutator records accepted equivalent mutants with a reason in a committed file and reports entries gone stale (unmeasured)

## History
- 2026-11-16 b8: created from Bun's flaky-tests list; child of note-is-a-bet (adds a retirement condition checked by code)
- 2026-11-16 b9: probation-for-new-checks (technique) attached from the rustc-dev-guide CI page; statement unchanged
- 2026-11-16 b11: refined with the static test selection study; statement unchanged
- 2026-11-16 b11: overlaps relation to checks-judged-by-action added; statement unchanged
- 2026-11-16 f-b11: static test selection study line removed (verifier b11: the source asks only for a reason per always-run entry, and an always-run list hides nothing); statement unchanged
- 2026-11-16 b20: flaky-tests-also-reveal-faults (evidence+) attached from the Chromium execution-failure flakiness paper; statement unchanged
- 2026-11-16 b22: refined with jsdom; statement unchanged
- 2026-11-16 b22: refined with Node.js reliability reports; statement unchanged
- 2026-11-16 b28: refined with mutator; statement unchanged
- 2026-11-16 b28: hand-kept-flake-list-grows (evidence+) attached; statement unchanged
- 2026-11-16 b32: commit-locks-went-stale (evidence+) attached from the C compiler post; statement unchanged
