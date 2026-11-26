# Harness engineering/10: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-10-supervision-and-effects.md (owner answer "Yes"), which replaced the automatic silence-means-failure rule, universal per-setting behaviour tests and mandatory idle shutdown, keeping the owner's no-silent-failure rule (sources/owner/2026-11-19-cost-of-error-policy.md, answer 2). These drafts only implement that answer, for actual conflicts only: one signed replacement and one unsigned one. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## bound-helper-process-footprint (signed; conflict: mandatory idle shutdown for every helper)
- Current signed record: consumption/agreed.json, agreed 2026-11-22T18:02:09.749Z; also in every Atlas pull snapshot.
- Current statement: "Helper processes an agent's tools start, such as language servers, keep holding memory and files after the agent moves on. Cap what each holds, close idle parts, and shut them down after inactivity, restarting on demand."
- Draft wording (40 words): "Helper processes an agent's tools start, such as language servers, keep holding memory and files after the agent moves on. Bound what they hold, clean them up safely, and stop idle ones unless correctness, latency or cost justifies keeping them."
- Display name: "Bound what helper processes hold" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## third-party-marker-shows-start-only (no direct record, not yet covered by any agreed bundle; narrow conflict: never shows activity, and only the agent judges completion)
- Current statement: "A marker another party sets, such as a reaction on a pull request, shows its work started, never that it is still running, since nothing obliges it to clear the marker. Code reports such observations; the agent judges completion."
- Draft wording (39 words): "A marker another party sets, such as a pull-request reaction, shows only what its verified meaning, source and freshness support; an old started marker proves neither current activity nor completion. Code or model judgment assesses completion under agreed checks."
- Display name: "Read a marker by its verified meaning and freshness" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Compatible, unchanged
- check-agent-config-in-code (signed 2026-11-18T16:27:37.678Z): checks configuration with deterministic code, as the decision requires where code can.
- check-a-setting-by-its-effect (signed 2026-11-18T16:27:33.801Z): checks a setting by the behaviour it changes; the decision applies this proportionately to consequential settings in the actual runtime, without a test per cosmetic setting or per run, which the statement does not demand.
- no-silent-failure (no direct record): silence is never taken as success, matching the decision's rule that no output proves neither success nor failure.
- stall-detector-outside-the-loop (no direct record): matches detection outside the blocked loop.
- turn-end-is-not-work-end (no direct record): matches accounting for pending work before closing.
- judge-liveness-by-process-identity (no direct record): pid plus start time as one example of a distinguishing identity.
- descendant-holds-the-handle (no direct record): matches accounting for descendants and shared handles.

## Closeout queue
- The reviewer accepted both drafts as faithful (review/codex-review/harness-engineering-10-audit-2026-11-26.md); both are queued for the theme closeout: bound-helper-process-footprint through an owner-accepted rewording proposal, export and pull (signed), and third-party-marker-shows-start-only through a direct statement edit with a History line (unsigned), before final bundling. The seven compatible ideas above stay unchanged. Nothing is applied now.
