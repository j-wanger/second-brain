# Harness engineering/1: faithful rewordings of its two governing ideas (drafts for review, 2026-11-26)

Source: sources/owner/2026-11-26-walkthrough-harness-engineering-1-code-and-model.md (owner answer "agreed"), which replaced the mandatory code-first build, the per-call comparison requirement and the ban on model-initiated write tools. These drafts only implement that answer; the wording follows the reviewer's alignment. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Both statements are kept under the 40-word cap.

## deterministic-baseline-first (signed)
- Current signed record: consumption/agreed.json, agreed 2026-11-16T05:55:50.816Z; also in every Atlas pull snapshot.
- Current statement: "Where code can do a step, use code rather than model judgment. Build the rule-based version first and add a model call only if it beats that baseline; where both run, cheap code checks gate the paid model step."
- Draft wording (33 words): "Use code for clear rules it performs reliably, and models for needed capability or worthwhile benefit. Compare simpler adequate alternatives proportionately on quality and total costs; put reliable useful checks before costly work."
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version) in the Atlas, export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## durable-writes-run-by-the-harness (no direct record)
- No direct signed record, and not yet covered by any agreed harness-engineering/1 bundle (it currently reads proposed).
- Current statement: "Run a write that must persist, such as saving a memory, as a command the harness runs, not as a tool the model calls. A model's tool call can go missing by mode or model, silently losing the write."
- Draft wording (34 words): "The workflow ensures required authorized writes complete or remain visibly pending or failed, checking the actual destination and result. Models may draft content or invoke write tools; optional model recall alone cannot ensure persistence."
- Path at closeout: direct statement edit in concepts/durable-writes-run-by-the-harness.md with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Display names (proposed with the rewordings)
- deterministic-baseline-first: "Choose code or a model by what the step needs" (slug kept).
- durable-writes-run-by-the-harness: "Required writes are ensured and verified by the workflow" (slug kept).

## map/1 (owner-agreed decision; minimal alignment draft, not applied)
- Conflict: map/1 is stricter than the approved harness-engineering/1. Its check (b) requires a recorded reason code cannot do the work or a code baseline the agent beat, and its Default and Why say to use code whenever code can do the work; harness-engineering/1 now also allows a model for a needed capability or a worthwhile benefit over feasible code, judged in proportion.
- Scope: only the code-versus-model clauses change. The principle, the question order otherwise, task-type traceability and inventory (i), the premise check (a), checkability and result checks (c) to (e) and (j), cost-of-error tolerances, standing-loop controls (f), counts (g), person-authored rationale (h), the gate list and all grading are unchanged. This reconciles today's explicit owner choice and broadens no control.
- Path at closeout: exact reviewer review, then an actual replacement of map/1's agreed record and bundle in the Atlas, with the old record preserved, alongside the idea corrections.
- Still a draft: nothing here is applied. At the closeout, the matching code-first clauses in map/1's governing idea (choose-the-work-mode) and in themes/map.md are inventoried for the same alignment, without widening today's scope or applying them now.

### Check (b)
- Current: "(b) a recorded reason code cannot do it, or a code baseline it beat ([decision: "Which steps run as code rather than model calls?"])"
- Draft: "(b) a recorded reason for using an agent rather than code under [decision: "Which steps run as code rather than model calls?"]: code cannot do the work reliably, or the agent supplies a needed capability or a worthwhile benefit over a simpler adequate code method, judged in proportion on quality, reliability, total cost, response time and maintenance"

### Check, closing parenthesis
- Current: "work code can do routes to code, never to the person"
- Draft: "work whose chosen adequate method is code routes to code, never to the person"

### Default
- Current: "if code can do it, use code, not an agent;"
- Draft: "if a simpler adequate code method meets the need, use code, not an agent, unless the agent supplies a needed capability or a worthwhile benefit judged in proportion under [decision: "Which steps run as code rather than model calls?"];"

### Why
- Current: "and where code can do the work the mode is code."
- Draft: "and where a simpler adequate code method meets the need, without an agent's needed capability or worthwhile benefit, the mode is code."
