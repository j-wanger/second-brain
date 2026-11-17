---
repo: peteromallet__desloppify
url: https://github.com/peteromallet/desloppify
commit: 3a7735d531a96b6a226bfbdc9fd662b14195f857
studied: 2026-11-16
files_read: [README.md, docs/SKILL.md, docs/scoring.md, dev/DEVELOPMENT_PHILOSOPHY.md, dev/QUEUE_LIFECYCLE.md, dev/review/README.md, desloppify/engine/_scoring/policy/core.py, desloppify/engine/_scoring/state_integration_subjective.py, desloppify/app/commands/review/packet/policy.py, desloppify/app/commands/suppress.py, desloppify/app/cli_support/parser_groups.py]
---
A code-quality harness built for coding agents: mechanical detectors plus LLM review produce a health score, and a persisted queue (`next` -> fix -> `resolve`) drives the agent across sessions, with several measures meant to stop the agent gaming the score.

## Items

### 1. idea: give an agent a numeric north-star only if it cannot be gamed; an optimizable score that tracks nothing is worse than none
file: `dev/DEVELOPMENT_PHILOSOPHY.md`
> This is the thing we care about most. If an agent can game the score to 100 without actually improving anything, the tool is worthless. So we put a lot of effort into making sure score improvement tracks real quality improvement:

### 2. technique: a tool-owned queue tells the agent the single next item and the exact resolve command, instead of letting it interpret scan output; state persists across sessions
file: `docs/SKILL.md`
> After scanning, **always run `desloppify next`** — it tells you exactly what to do, in order. Don't interpret the scan output yourself or ask the user what to do. Just run `next` and follow its instructions.
file: `dev/QUEUE_LIFECYCLE.md`
> They do not silently complete open queue-tracked issues just because a detector
> stopped reporting them in the latest scan.

### 3. technique: three score modes; "strict" counts wontfix as failure, and "verified_strict" also counts agent-claimed fixed and false_positive as failures until confirmed
file: `desloppify/engine/_scoring/policy/core.py`
>     "lenient": frozenset({"open", "deferred", "triaged_out"}),
>     "strict": frozenset({"open", "wontfix", "auto_resolved", "deferred", "triaged_out"}),
>     "verified_strict": frozenset({"open", "wontfix", "fixed", "false_positive", "deferred", "triaged_out"}),

### 4. technique: blind review: the target score is stripped from the config packet given to LLM reviewer subagents, so they cannot anchor to it
file: `desloppify/app/commands/review/packet/policy.py`
> def redacted_review_config(config: dict[str, Any] | None) -> dict[str, Any]:
>     """Return review packet config with target score removed for blind assessment."""
>     if not isinstance(config, dict):
>         return {}
>     return {key: value for key, value in config.items() if key != "target_strict_score"}

### 5. instance: docs say scores landing near the target are auto-reset as gaming, but the code disables that check because blind reviews made legitimate convergence the likelier cause (unmeasured)
file: `docs/SKILL.md`
> - Target-matching scores trigger auto-reset to prevent gaming. Use the blind-review workflow described in your agent overlay doc (e.g. `docs/CLAUDE.md`, `docs/HERMES.md`).
file: `desloppify/engine/_scoring/state_integration_subjective.py`
>     Previously applied anti-gaming penalties when multiple dimensions
>     scored near the target. Disabled because blind-packet subagent
>     reviews cannot anchor to the target score, making false positives
>     (legitimate score convergence) more likely than actual gaming.

### 6. technique: resolving or suppressing an item requires a free-text attestation that must contain the phrases "I have actually" and "not gaming", checked by keyword
file: `desloppify/app/cli_support/parser_groups.py`
>             "Required anti-gaming attestation. Must include BOTH keywords "
>             "'I have actually' and 'not gaming'. Example: "
file: `desloppify/app/commands/suppress.py`
> _JUDGMENT_ATTESTATION_REQUIRED = ("not gaming",)

### 7. instance: subjective LLM review carries 75% of the score versus 25% for mechanical detectors, on the stated view that real quality lives in design judgment (unmeasured)
file: `docs/scoring.md`
> | **Mechanical** | 25% | Automated detectors (code smells, duplication, security, etc.) |
> | **Subjective** | 75% | AI code review assessments (architecture, elegance, contracts, etc.) |

### 8. instance: run review subagents in waves of 3-5, since launching 20+ at once can exhaust quota and return nothing usable (unmeasured)
file: `docs/SKILL.md`
> **Subagent parallelism limit:** Do not launch every review batch at once. Run subagents in small waves, usually **3-5 concurrent agents**, and wait for a wave to finish before starting the next. If agents return empty, partial, or rate-limit-shaped results, reduce the wave size and retry only failed batches. Launching 20+ subagents at once can exhaust API quota and produce no usable review output.

### 9. instance: maintainer PR triage pipeline gives each accept a devil's advocate and each reject an angel's advocate, writing per-stage files so stages cannot corrupt each other (unmeasured)
file: `dev/review/README.md`
> - **Separate files per stage.** Stage 1 writes `pr-486.json`. Stage 2 writes `pr-486.stage2.json`. Neither can corrupt the other. Stage 3 reads both.
> - **Symmetric scrutiny.** Accepts get a devil's advocate (default NO). Rejects get an angel's advocate (default YES). Every item gets challenged from the opposite direction.
