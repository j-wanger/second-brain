# Second Brain: bounded completion checklist (updated 2026-11-25, after the owner's nine answers)

Goal: the agreed design and a usable process, from the store's current content: a project's purpose, then the relevant agreed decisions and ideas, explicit choices and trade-offs, implementation checks, and measured feedback into the store. Prepared by the orchestrator for independent review (Codex). Four records stay distinct: direct signed text (agreed.json), owner policy adoption (the nine answers), audit acceptance (./sb batch audit), feature verification (consumption/ checks). Inactive lanes and the closed nana-pi study stay outside current operation.

Status key: **done** (implemented, evidence named, accepted by the reviewer for the scope stated), **review** (implemented, awaiting review), **open**.

## A. Integrity of the active ingest workflow (review/workflows/ingest-one.js, scripts/batch.py, scripts/completion.py)
| # | Item | Status | Evidence |
|---|---|---|---|
| A1 | Validate-before-main merge (inactive lanes path) | done (r12) | gaps file; test_batch.py merge cases |
| A2 | Revision binding (snapshot-v1) | done (r15, dea682ec) | gaps file; test_batch.py binding cases |
| A3 | Final state after repairs | done; exercised once in a real batch | completion.py final_check (footprint now includes material items; incomplete footprint fails closed), batch_status; test_batch.py 160/160; b191 final stage 2/2 |
| A4 | The audit, not the workflow, decides completion | open (structural limit) | ingest-one.js returns pending-audit, needs-placement or a stop, never ok; the audit now runs lint --batch B and content coverage (90562387); the orchestrator records its exit code in runs/B.json. Nothing enforces that it is run |
| A5 | Required retrieval evidence | done (r22, tested scope) | ./sb batch retrieval B; audit recomputes packets at the pinned target. Packets are material supplied, not proof of reading |
| A6 | Unclear verdicts stay unresolved | done for snapshot-v1 (r18) | unresolved_original; legacy first-stage unclears only counted |
| A7 | Historical metric label | done | features/measure.md |
| A8 | Decision-fit judgment for additions under agreed decisions | done (C1 review, tested scope) | VERIFY.md decision-fit lens; ingest-one.js verifier prompt; completion.record_assessed; test_assessed.py, test_batch.py real-audit case |

## B. Owner state (Atlas to store)
| # | Item | Status | Evidence |
|---|---|---|---|
| B1 | Live sync | done | review/atlas-pulls/2026-11-25-2/ (complete: 186 state, 23 proposals); pull 67069b3f. 165 direct sign-offs, 0 decision sign-offs, 9 question answers (20:53:42-20:54:17Z) |
| B2 | Pull only from a complete snapshot; owned changes only | done (r19-r20, fixture scope) | review/atlas-pulls/README.md; test_batch.py pull cases |
| B3 | Owner answers: ledger and flat owner sources, card snapshots | done (r19-r20); exercised live | review/owner-answers.jsonl (9 events); sources/owner/2026-11-25-answer-*.md; reviewer checked all nine against the live export |
| B4 | Decision ids in the database | done (r21, mock database) | template dbId/fromDbId; pull decodes '~'. No live decision sign-off yet |
| B5 | Coverage under the owner's rule (scope-of-decision-signoff = b) | done (C1, tested scope) | review/specs/c1-decision-signoff-bundle.md; scripts/coverage.py; test_coverage.py 67; lint governance; Atlas parity on 8,806 items; reviewer's desktop and phone probe. Live branch untested until the owner agrees a decision |
| B6 | Rewording accepted in an owner answer | done (C1 review) | review/answer-applications.json; frozen proposal and answer event; lint and Atlas share the predicate; later direct sign-off supersedes |

## C. The owner's nine answers (2026-11-25): implementation, per answer
Source of truth for status: review/owner-answers-2026-11-25.md (one row per answer with the commit and check that implements it). Summary: theme-cite-gate a (code, 0011823c); scope-of-decision-signoff b (C1); strong-models b (no change needed); severity b (b191 idea; decision improving-the-harness/1 aligned, audit open; signals routing in code, 90562387); single-report a (PROCESS.md rule; b191 finding); limits-detail a, notes-and-word-cap b, interrupt c (b191; decision harness-engineering/9 aligned, audit open), rerank-blend a (b191). b191 audit exit 0. No owner question is open.

## D. Project use
| # | Item | Status | Evidence / acceptance |
|---|---|---|---|
| D1 | Self-application example with measured feedback | done | features/repair-completion.md; measured feedback sources/runs/run-b191-e1.md (separate retrospective record): final stage run once, 2/2 resolved, caught nothing the verifiers missed; own-unchecked-output-compounds stays partial |
| D2 | Stale active guidance | done | PROCESS.md, feature records; root docs are the reviewer's |

## E. One meaningful real run
| # | Item | Status | Acceptance |
|---|---|---|---|
| E1 | b191, the owner-answer batch, through ingest-one.js | done (audit exit 0, every check ok) | runs/b191.json; review/runs/b191-audit-2.json (first audit exit 1, review/runs/b191-audit-1.json, kept). Reviewed and amended run: harness 90562387, target v4 fdcb4a04, format correction of the verifier runs (orchestrator prompt-scope error), final stage 2/2 resolved. Coverage binding and receipts not exercised (no agreed decision) |

## Outside current operation (explicit)
- Parallel lanes (scripts/workflows/lanes-ingest.js): inactive.
- Proposed decisions (72, none agreed) are proposals; an agreement now records a bundle.
- The nana-pi navigation study: closed.

## Publication
- Atlas https://claude.ai/artifact/Mhf82dqFWad7Sg9HgoZ6aX: version 43 (1795634148-ef6a) from 189ef814, page tests 189/189 on that build; version 44 (1795634272-317d) from ad716b82, a content-only rebuild adding the D1 feature, with a focused check (the feature node with six governing links and its project; codec, saved-card wording and tooltip markers) and no browser-suite rerun. Both readbacks contain the local page verbatim. Existing database capability and access carried forward; private to the owner. No live answers or sign-offs were created.
- Version 45 (1795634516-ea37) from e44d6e45: context-only correction to the theme-cite-gate card (names the two uncited ideas behind the lint errors and the E1 dependency; question, ids and options unchanged; no answer recorded). Focused readback: local page verbatim, new context present, option wording unchanged.
- Version 46 (1795637512-3c4e) from 759f8677: Questions priority filter (owner request: too many questions). Only theme-cite-gate is blocking; Blocking is the default, All questions shows all nine blocking first. Tests: full browser run on this build 207/213, node exit 1, the only failure being the default-filter check placed after queue navigation (6 layouts); moved to first entry on a fresh page, focused rerun 6/6, node exit 0; reviewer's independent desktop and iPhone 13 probe exit 0. Readback contains the local page verbatim. Capabilities and access carried forward. No answer recorded; E1 unstarted.
- Version 47 (1795642553-5633) from cf089eb2 (buildCommit 13f99e29): C1 decision sign-off bundles, assessed-since-agreed labels, answer-accepted rewording, removed theme gates in force. Full browser run on this build 243/243, node exit 0; reviewer's independent desktop and phone probe (8,806-item parity, signing, replaced payload, withdrawal) exit 0. Readback contains the local page verbatim. Capabilities and access carried forward. No live approvals created.
- Version 48 (1795646966-9543) from c844a7b3 (buildCommit 7e14cd7b): content-only rebuild after b191 (E1, audit exit 0) and the reviewer's root docs; template unchanged since cf089eb2, so no browser-suite rerun; focused check of b191's items on the page (renamed production-loop idea, redirect technique with the corrected timing, single-report finding, answer-accepted label, and the owner Notes source path exported in the page data; this shows the reference is exported, not that a Notes paragraph is rendered, since the Atlas omits Notes sections). Readback contains the local page verbatim. Capabilities and access carried forward. No live approvals created.

## Independent acceptance (reviewer, Codex, 2026-11-25)
- ./sb batch audit b191 rerun independently: exit 0, every check passed, JSON identical to review/runs/b191-audit-2.json; both repair obligations resolved at 899c0871; no owner answer outstanding.
- 41598dc9 checked: D1 record marked retrospective; the v48 Notes receipt corrected.
- Atlas version 48: readback contains local site/index.html verbatim; served SHA-256 16c0d0940a9fe019ceef8f62ab843a59c96d091580d659f64dcb29e808d414dd; buildCommit 7e14cd7bd899f961ce3bc3b5479b17997d3c4167.
- Final desktop and iPhone probe: PASS on 8,808 items (coverage parity, bundle save, tampered payload rejected, withdrawal, empty decision, Blocking 0 open); no browser errors, no horizontal overflow. Reviewer's output: /tmp/codex-b191-atlas.txt (outside the repository).
- Scope: this closes the agreed current-process and owner-answer pass. It does not establish general benefit to the project and does not adopt any proposal.
- Limits kept explicit: n = 1 reviewed and amended run; resolver, verifiers, fixer and final verifier are one model family; nothing enforces that the audit is invoked; outside edits in a shared checkout reach a running batch; live decision agreement not exercised (no decision agreed); proposed decisions, including improving-the-harness/1 and harness-engineering/9 (audit open), still need their own audit and the owner's adoption.
- Version 49 (1795653495-234f) from 68a25976 (buildCommit ad54d369): map theme closeout (map/1-3 checks repaired per the owner walkthrough, audit passes with the reviewer's receipt review/codex-review/map-audit-2026-11-25.md; agent-boundaries/4 aligned). Content-only rebuild; template unchanged since cf089eb2; focused check of the changed decision text on the page. Readback contains the local page verbatim. Capabilities, access and data carried forward. No live agreements created.
- Version 49, reviewer's independent verification (Codex): local site/index.html verbatim in the served readback; served SHA-256 009ff2ab236a0fff3f3015f30a89b0092483eb82b4cbb6d1cfc7067a0d175de3; build ad54d36911cc154e543251b777c212a872a1e2b0. Final desktop and phone probe: node exit 0, 8,808-item parity and all bundle cases pass (reviewer's output /tmp/codex-foundations-atlas.txt, outside the repository). No live decision records exist; the owner's final Atlas recording step is pending.
- Decision agreements recorded 2026-11-26T01:16:04.456Z under the owner's explicit authorization (sources/owner/2026-11-25-walkthrough-recording-authorization.md): decision:map~1 (6 items, fp d849f116f4183d28, decision_rev bf01067ce74dda56), decision:map~2 (5 items, fp d714dc3011e7daa6, decision_rev ba30eb4ba3619162), decision:map~3 (0 items, fp be6264c7e5300ede, decision_rev 1271fa67b0325cc9), all built from the served v49 page data (SHA-256 009ff2ab…, build ad54d369) and identical to coverage.make_bundle on that commit. One atomic batch of three new documents. Before and after exports (raw, unchanged): ~/second-brain-lanes/atlas-record-maps-2026-11-25/before and after; only those three added, all 186 existing state and 23 proposal documents byte-identical. Read back: each record exactly as written, fingerprint recomputed, no bundle problem. Pulled from the normalized copy review/atlas-pulls/2026-11-25-3 (pull exit 0, 5b10f34f): 168 agreed records; backend decision_state agreed for all three; every bundled item reads agreed (controls-follow-cost-level through its own direct agreement). Assessed-addition promotion not exercised.
- Reviewer's independent verification of the foundation recording (Codex): through the normalized pull 2026-11-25-3, the canonical cache holds decision:map/1, map/2 and map/3 as agreed with bundle_ok true, 6, 5 and 0 items, every item effective agreed; normalization preserved the data bytes and changed only the three file names. HANDOFF updated by the reviewer in ed8609aa.
