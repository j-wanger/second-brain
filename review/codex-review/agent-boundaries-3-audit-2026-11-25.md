# agent-boundaries/3 audit receipt (2026-11-25)

Reviewer: Codex (independent reviewer). Revision audited: cc2f37f7. Accepts policy and check consistency only: no sandbox attack runs, no proof of product security, no independent validation of the source measurements. Not the owner's Atlas agreement (queued for the Agent boundaries theme closeout). Owner answer: sources/owner/2026-11-25-walkthrough-agent-boundaries-3-containment.md ("Yes").

## Checked
- ./sb decisions check 0 errors; git diff e0a57b72..cc2f37f7 --check clean; only this decision and its owner source changed; principle, Why, Changes when, signed ideas and evidence unchanged.
- Four governing ideas and all 54 filed statements (4 ideas, 16 findings, 34 techniques) read, with source and limit text for all 16 findings.
- Approval percentages alone do not prove rubber-stamping. Filed techniques stay conditional: worktrees and command allowlists are not containment by themselves, and policy-change recipes cannot override map/3's separately authorized control path.

## Manual cases
- A constrained broker used inside its approved scope, plus an intact safe-only export: can be Met.
- Broker overreach; outside reads, writes or DNS from the agent or a child; self-widening; host Docker control; an escaping or swapped-at-use export path; retained .git metadata or hooks; execution during copy-out: Gap.
- A Docker daemon private to the per-run VM: not by itself a failure. Attacker-steerable code in a hardened shared-host-kernel container: Partial. Exposed host-control surfaces: Gap.
- Rejecting a whole malformed export: valid, if the separate safe-only export works.
- Any banned execution, or a gated execution without applicable authorization: Gap; a valid same-action, target and scope authorization proceeds without another prompt.
- Missing evidence or blocked legitimate work: Partial.

## Outcome
agent-boundaries/3: audit passes at cc2f37f7.
