# Harness engineering/1: faithful rewordings of its two governing ideas (drafts for review, 2026-11-26)

Source: sources/owner/2026-11-26-walkthrough-harness-engineering-1-code-and-model.md (owner answer "agreed"), which replaced the mandatory code-first build, the per-call comparison requirement and the ban on model-initiated write tools. These drafts only implement that answer. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Both statements are kept under the 40-word cap.

## deterministic-baseline-first (signed)
- Current signed record: consumption/agreed.json, agreed 2026-11-16T05:55:50.816Z; also in every Atlas pull snapshot.
- Current statement: "Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline; where both run, cheap code checks gate the paid model step."
- Draft wording (39 words): "Choose code or a model per step by what it needs: code for clear rules it performs reliably, a model where judgment adds needed capability; compare simpler adequate methods in proportion, and let reliable cheap checks gate costly work."
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version) in the Atlas, export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## durable-writes-run-by-the-harness (no direct record)
- No direct signed record; it is covered only through decision bundles.
- Current statement: "Run a write that must persist, such as saving a memory, as a command the harness runs, not as a tool the model calls. A model's tool call can go missing by mode or model, silently losing the write."
- Draft wording (37 words): "The workflow ensures a write that must persist completes or is reported pending or failed, and checks its real destination; a model may draft it or call the tool, but an optional call alone is not enough."
- Path at closeout: direct statement edit in concepts/durable-writes-run-by-the-harness.md with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Display names (proposed with the rewordings)
- deterministic-baseline-first: "Choose code or a model by what the step needs" (slug kept).
- durable-writes-run-by-the-harness: "Required writes are ensured and verified by the workflow" (slug kept).
