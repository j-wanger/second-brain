---
repo: tanjalshukla__HedwigCLI
url: https://github.com/tanjalshukla/HedwigCLI
commit: bdbb4298def4b9d92c0d619451738f307775f319
studied: 2026-11-16
files_read: [README.md, SPEC.md, AGENTS.md, CHANGELOG.md, plugin/README.md, plugin/bin/hedwig-decide.py, sc/policy.py, sc/ml_policy.py, sc/hypothesis_bank.py, sc/model_risk.py, sc/run/apply_stage.py]
---
A governance layer for coding agents (a research CLI and a Claude Code hooks plugin) that decides per proposed file edit whether to auto-apply, flag, pause for human review or deny, learning that line from per-repo decision traces.

## Items

### 1. technique: Approval policy starts as a hand-weighted heuristic and hands over to an online logistic-regression classifier after 10 real developer decisions (isotonic calibration after 20); which scorer fired is recorded in every trace.
file: `sc/ml_policy.py`
> MIN_SAMPLES_FOR_LEARNED: int = 10
file: `sc/ml_policy.py`
> _CALIBRATION_MIN_SAMPLES: int = 20
file: `sc/policy.py`
> if classifier is not None and classifier.ready():
>         return classifier, "learned"
>     return _heuristic_scorer, "heuristic"
file: `SPEC.md`
> **Cold start.** `build_cold_classifier()` creates an uninitialized
> `SGDClassifier` seeded with a single zero+one pair so `partial_fit` has seen both
> classes. **No synthetic labels.** The `HeuristicScorer` carries all cold-start
> behavior until real decisions accumulate

### 2. technique: A deterministic, model-independent security floor runs after all learned and preference layers and can only tighten: a security-sensitive file scored "proceed" is forced to human check-in, because a learned scorer can drift toward approving everything.
file: `sc/run/apply_stage.py`
> The learned PolicyClassifier can drift toward "approve everything" after
>     enough low-risk auto-approvals and return ``proceed`` for a
>     security-sensitive file — which would auto-apply before any surfaced-branch
>     gate runs.
file: `sc/run/apply_stage.py`
> if decision.action == "proceed" and risk.is_security_sensitive:
>         return PolicyDecision(
>             action="check_in",

### 3. technique: Inferred user preferences sit in a hypothesis bank: each trace adds evidence for or against; a candidate surfaces at 0.70 support over 3 or more traces, is kept as rejected at 0.30 or below, and changes nothing until the developer confirms it.
file: `sc/hypothesis_bank.py`
> SURFACE_CONFIDENCE = 0.70   # evidence_for / total >= this → surface
> PRUNE_THRESHOLD    = 0.30   # evidence_for / total <= this → prune
file: `sc/hypothesis_bank.py`
> MIN_EVIDENCE       = 3
file: `SPEC.md`
> that fires in the cascade. Declined → stays in the bank with status. Nothing
> affects behavior until the developer confirms.**

### 4. technique: An LLM "noticer" runs every 5 turns over a digest of decision traces and must cite real trace IDs for each proposed pattern; candidates with no valid citation are dropped as hallucinated evidence.
file: `sc/hypothesis_bank.py`
> LLM_GENERATION_INTERVAL = 5
file: `sc/hypothesis_bank.py`
> # Validate citations against the trace store. An observation with no
>         # real traces backing it is dropped — that's the "no hallucinated
>         # evidence" gate.
file: `sc/hypothesis_bank.py`
> if not valid_cites:
>             continue

### 5. technique: Regret loop: an auto-approved edit later reverted, denied or failing verification is replayed once as a negative classifier update that does not count toward the sample gate.
file: `SPEC.md`
> `regret.py::detect_regret_events` walks session traces in order: an
> auto-approved action followed by a denial, failure report, or verification
> failure becomes a `RegretEvent`
file: `sc/run/apply_stage.py`
> classifier.update(pi, approved=False, count_sample=False)

### 6. technique: A costly LLM adversarial-reviewer call is gated by cheap deterministic triggers (new file, security-sensitive, blast radius of 4 or more, diff of 80 or more lines, risky change pattern, no history); otherwise its score stays at a neutral 0.5.
file: `sc/model_risk.py`
> if risk.is_new_file:
>         return True
>     if risk.is_security_sensitive:
>         return True
>     if risk.blast_radius >= 4:
>         return True
>     if risk.diff_size >= 80:
>         return True
file: `sc/model_risk.py`
> Bedrock call; the caller leaves ``model_risk_score`` at its 0.5
>     "no opinion" default, which contributes zero in the heuristic.

### 7. technique: Hard deny (blocking the tool call with an actionable reason fed back so the agent revises) is reserved for high-risk edits to existing files; new files never get denied since the agent has nothing smaller to revise toward.
file: `plugin/bin/hedwig-decide.py`
> deny BLOCKS the tool call, so it's reserved for genuinely high-risk
>     actions — firing it on every check-in would trade prompt-fatigue for
>     retry-fatigue.
file: `plugin/bin/hedwig-decide.py`
> if is_new_file:
>         return False

### 8. technique: Fast approvals are treated as rubber stamps and down-weighted (under 5 s count 0.5x), while deliberate review (avg_response_ms > 15000) adds trust.
file: `SPEC.md`
> | History | Prior approvals (rubber-stamp-discounted) | +0.4 per | Rubber-stamps <5s count 0.5× |
file: `sc/policy.py`
> if policy_input.avg_response_ms < 5000:
>             reasons.append("~history:quick approvals are down-weighted")
>         elif policy_input.avg_response_ms > 15000:
>             score += 0.15

### 9. instance: When the host owns the approval prompt and hides clicks from hooks, learn from edit outcomes instead: a surviving edit is positive, a reverted or verification-failing one is regret. (unmeasured)
file: `plugin/README.md`
> Claude Code owns the native approve/deny prompt — a user's click there is invisible to hooks. So Hedwig learns from what actually happens to an auto-applied edit:
file: `plugin/README.md`
> - **Positive** — the edit survives the session.

### 10. instance: Oversight preferences are scoped per repo and per session, not per developer, justified by a cited external result (SWE-chat ICC = 0.249) that developer style is unstable across sessions. (unmeasured)
file: `SPEC.md`
> **Key empirical finding:** developer style is **not** stable across a person's
> own sessions (SWE-chat ICC = 0.249). Per-developer personalization would encode
> noise — so preferences are per-session and per-repo, never per-person.

### 11. finding: In a pilot of 2 tasks and 11 operations, Hedwig caught 4/4 check-ins a cautious developer wanted, vs 2/4 for agent plus rules and 0/4 for the baseline.
file: `SPEC.md`
> unnecessary-interruption / missed-check-in rates. The pilot (2 tasks, 11 ops)
> shows Hedwig catching 4/4 cautious-developer check-ins vs. 2/4 for agent+rules
> and 0/4 baseline.
limits: pilot of 2 tasks, 11 ops; number of participants, trials and model not stated.
