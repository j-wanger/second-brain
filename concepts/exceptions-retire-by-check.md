---
name: Every exception records its scope and an exit or reconsideration condition
aliases: [known-flake list pruning, skip list staleness, forced retirement]
kind: process
parent: note-is-a-bet
theme: verification
io: {input: "an exception list (known flakes, known failures, skipped tests, rules)", operation: "state with each entry its scope and the condition that ends it or triggers reconsideration, and verify that condition, by code where it helps or by review", output: "a list whose entries end when their exit is verified, while justified lasting exclusions stay visible"}
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: checks-judged-by-action, type: overlaps, why: "shared: retirement rests on stated evidence; differs: that idea judges checks by their contribution, this one verifies an exception's exit"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: an aid or exception can be removed when evidence shows the need it answers has ended; differs: this covers any exception list, with its exit verified, by code where it helps"}
---
An exception (known-failure label, skip, suppression or waiver) records its reason, scope, follow-up, required authority and remaining coverage, with an ending or reconsideration condition. Verify its exit, by code where it helps; silence does not prove repair.

## Implementations
- notes/items/gh-nodejs-node-blob-main-test-parallel-parallel-status.md: per-platform status files list known-bad tests under issue links; FLAKY entries still run, SKIP entries do not
- notes/items/gh-mizchi-mutator.md: mutator records accepted equivalent mutants with a reason in a committed file and reports entries gone stale (unmeasured)
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: the runner's expectations file warns one substring entry silently deletes a whole file's coverage on matching platforms (the case to avoid)
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: a Facebook talk: a failing test returns to good when it passes again, a checked exit from quarantine (unverified talk summary)
- notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md: give each quarantine entry an expiry date in config, so on expiry the test rejoins the blocking set without anyone remembering (unmeasured)
- notes/items/gh-jsdom-jsdom.md: a conformance suite's ledger gives each expected non-pass a reason, and a test that passes while marked fail is reported as an error, so the ledger cannot go stale silently
- notes/items/gh-nodejs-reliability.md: a flaky test unfixed for a month gets a FLAKY entry in a status file, so its failure reports as TODO and the build passes; 25 entries, no retirement check described (the case to avoid)
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's skip list header warns an entry removes a whole file and goes stale invisibly; the known-flake list is pruned by a stated rule
- notes/items/gh-dotnet-arcade-blob-main-documentation-build-20analysis-knownissues-md.md: the note argues a known-failure match should label and count a failure, never pass a gate, since passing is quarantine by another name (unmeasured)
- notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md: Bitbucket's shipped quarantine is only metadata the build must turn into a skip, with no documented automatic exit; such lists rot (the case to avoid)
- notes/items/gh-nodejs-node-blob-main-test-parallel-parallel-status.md: the note's lesson: the list works, its unchecked parts (links, dead entries, age) rot; give each entry a date and fail on one naming no test
- notes/items/atlassian-com-blog-atlassian-engineering-taming-test-flakiness-how-we-built-a-sc.md: Flakinator moves a flagged test out of the blocking pipeline but keeps running it elsewhere, and reintroduces it after a configured healthy period (vendor claim; period not given)
- +2 more like these: notes/items/factory-ai-using-linters-to-direct-agents.md (rules never retired; avoid); notes/items/slack-engineering-handling-flaky-tests-at-scale-auto-detection-suppression.md (ticketed, no checked exit; avoid)
- notes/items/gh-reticlehq-reticle.md: each flake-ledger entry needs an issue and an expiry (30 days by default); a script fails malformed entries everywhere, expired ones only where someone can act
- notes/items/gh-thoughtworks-talisman.md: ignore_detectors and allowed_patterns entries check no checksum and never expire (the case to avoid; read in code)
- notes/items/gh-guidepup-virtual-screen-reader.md: test/wpt-jsdom/to-run.yaml maps each expected failing, timing-out or skipped test file to a status and a one-line reason, with no stated retirement condition
- notes/items/doi-org-10-1145-3468264-3468609.md: a test that runs on no leg is deleted, not kept as skipped (the note's reading)
- sources/repos/Dicklesworthstone__destructive_command_guard.md: each exception a human grants is scoped to the exact command and working directory and retires by time limit or, by default, single use (unmeasured)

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
- 2026-11-16 b34: Implementations line from the Atlassian flakiness post; statement unchanged
- 2026-11-16 b34: second Implementations line from the same post; statement unchanged
- 2026-11-16 b34: third Implementations line from the same post; statement unchanged
- 2026-11-16 b35: refined with OpenClaw's test-writing guide; test-line-ratchet-grants-piled-up (evidence+) attached; statement unchanged
- 2026-11-16 b35: flaky-builds-shipped-more-crashes and isolation-hides-flakes (evidence+) attached from the flaky-test survey; statement unchanged
- 2026-11-16 b35: refined with Factory's linters post (counted line); the OpenClaw line moved into the count for room, content kept; statement unchanged
- 2026-11-16 b38: allocation-ratchet-grew-not-braked (evidence+) attached from the test-audit ledger; statement unchanged
- 2026-11-16 b38: time-based-promotion-promoted-nothing (evidence+) and defect-ledger-with-review-by (technique) attached from Andon; statement unchanged
- 2026-11-16 b38: refined with CPython's CI change router (counted line); statement unchanged
- 2026-11-16 b38: refined with Captain (counted line); quarantine-still-runs-and-prints (technique) attached; statement unchanged
- 2026-11-16 b38: exact-mode-fails-unused-declared-edges and exemption-needs-reason-and-a-hit (techniques) attached from tach; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: dead-entries-in-reasoned-exemption-list (evidence+) attached from ctxlint; statement unchanged
- 2026-11-16 b39: run-alone-did-not-cure-flake (evidence+) attached from GitHub's flaky-builds post; statement unchanged
- 2026-11-16 b40: refined with Slack's flaky-test post (counted line, bare path for room: suppress in source through a ticket-linked commit, give each quarantine an expiry); rate-filter-hid-test-state-changes and re-enabling-suppressed-tests-hard (evidence+) attached; statement unchanged
- 2026-11-16 f-b35: OpenClaw counted entry removed (verifier b35, log 4756: stored twice, and 'no exit' is not in the note); test-line-ratchet-grants-piled-up detached (log 4755)
- 2026-11-16 f-b38: CPython counted entry removed (verifier b38, log 5224: the widening list is the note's proposal for a project, kept only as its applies line) and Captain counted entry removed (log 5241: already stored as quarantine-still-runs-and-prints)
- 2026-11-16 f-m-b35: mutator entry unfolded back to its full line (verifier m-b35, log 5375: the fold lost that each accepted exception carries a reason in a committed file); count +5 to +1 with the three removals above; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 2 lane count line(s) merged into one
- 2026-11-16 m-b39: count line rebuilt from the fix lane (+1, factory) plus b40's Slack entry: the code merge had re-added the OpenClaw, CPython and Captain entries the verifier removed and cut their glosses; statement unchanged
- 2026-11-16 b43: evidence attached from Lessons Outlive Their Failures; statement unchanged
- 2026-11-16 b43: evidence attached from Chromium's commit-queue doc; statement unchanged
- 2026-11-16 b43: evidence attached from ChromiumOS repohooks; statement unchanged
- 2026-11-16 b44: quarantine-pile-doubled (evidence+) attached from Dropbox's Athena post; statement unchanged
- 2026-11-16 b45: Implementations line from dotnet Build Analysis Known Issues; statement unchanged
- 2026-11-16 b46: refined with Node's parallel.status (two lines); flake-entry-links-went-stale and flake-list-accreted-dead-entries (evidence+), drop-exception-with-the-fix (technique) attached; statement unchanged
- 2026-11-16 b46: refined with Bun's runner script; statement unchanged
- 2026-11-16 f-b40: Slack entry marked the case to avoid (verifier b40, logs 5753, 5754): suppressions carry a ticket but no checked exit, and the expiry was the note's proposal for a project; statement unchanged
- 2026-11-16 f-b44: Athena note's Facebook-talk exit rule added (verifier b44, missed); statement unchanged
- 2026-11-16 f-b47: refined with the reticle study (verifier b47, log 6963: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b47: refined with Talisman (verifier b47, log 7000: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-m-b47b: lines reordered to fit the cap with every uncounted line at 30 words or fewer (verifier m-b47b; the df40e62 shortest-first reorder had no log or History line): jsdom (32 words) and nodejs-reliability (37) moved into the counted lines; the f-b47 reticle line shortened (own line) to 25 words; text unchanged
- 2026-11-16 b65: refined with Camunda's flaky test gate; statement unchanged
- 2026-11-17 f-b65: Camunda line removed (verifier b65, log 10120): it repeats green-rerun-cleared-unfixed-flakes and the technique clear-flake-on-touch-then-clean-runs on this idea; statement unchanged
- 2026-11-17 b80: refined with virtual-screen-reader; statement unchanged
- 2026-11-17 b82: refined with the disabled-tests study; four findings and two techniques attached; statement unchanged
- 2026-11-17 f-b82: disabled-tests line cut to the delete-not-skip rule (verifier b82, log 12500): the return and deletion rates are already in disabled-tests-rarely-return; statement unchanged
- 2026-11-17 f-b91: Implementations line from the destructive_command_guard repository, moved from self-granted-gate-exceptions-pile-up (verifier b91, log 13601); statement unchanged
- 2026-11-17 b102: refined with the Andon repo study; statement unchanged
- 2026-11-17 f-b102: Andon warn-first line removed: 'promote once tuned' names no code-checked exit; held as a Sources line on probation-for-new-checks (verifier b102, log 14708); signed-off statement unchanged
- 2026-11-17 b112: refined with the skill-up repo study; statement unchanged
- 2026-11-17 f-b112: skill-up line moved to a Sources line on probation-for-new-checks (verifier b112, log 15883): promotion after measured reliability names no code-checked exit, as f-b102 ruled for Andon
- 2026-11-26 verification closeout: metadata aligned with the approved verification/11 (review/verification-11-metadata-2026-11-26.json): relation why (to checks-judged-by-action); relation why (to scaffolding-expires-with-the-model); io.operation; io.output
- 2026-11-26 p: owner accepted proposal exceptions-retire-by-check@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-11-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
