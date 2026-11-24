---
repo: lloydjf__ratchet
url: https://github.com/lloydjf/ratchet
commit: 350a343f4d3e02df53d53f55697db788d87679cb
studied: 2026-11-16
files_read: [README.md, bench/results/2026-10-16/report.md, docs/VERIFIED.md, docs/adr/0003-hold-the-agents-model-tier-constant-across-replay.md, docs/adr/0005-cassettes-for-side-effecting-tools.md, docs/adr/0006-level-0-deterministic-check-before-any-model.md, docs/adr/0007-agreement-rules.md, docs/adr/0008-drift-is-a-first-class-pair-outcome.md, docs/adr/0020-ultra-confirms-cascade-blocks.md, docs/adr/0021-stacked-edits-never-ship-held-work.md, docs/adr/0023-control-replays.md, docs/adr/0024-nano-shortcut-gate.md, ratchet/judge/cascade.py, ratchet/judge/level0.py, ratchet/judge/drift.py, ratchet/judge/delimiters.py, ratchet/judge/side_effects.yaml, ratchet/judge/opinions.py, ratchet/proxy/policy.py, ratchet/mocktools/unexpected.py, ratchet/orchestrator/controls.py]
---
Ratchet is regression CI for agents that edit their own skills: it replays the user's blessed past runs ("goldens") against the edited skill in a sandbox with cassette-served side effects, judges each golden/replay pair with a deterministic diff plus a three-tier LLM judge cascade, and merges, holds or reverts the skill edit in git.

## Items

### 1. finding: On 35 labeled skill edits, the cascade had 0.80 detection recall with 0.00 false blocks on cosmetic edits at $0.0384/verdict; single judges blocked cosmetic edits (Nano 1.00, Super 0.75, Ultra 1.00), Ultra-only costing $0.0910.
file: `README.md`
> | **`cascade`** (Level 0 → Nano → Super → Ultra, Tavily, controls) | **0.80 (20/25)** | 0.36 (9/25) | **0.00 (0/8)** | **0.00 (0/2)** | **1.00 (2/2)** | **$0.0384 · $0.0948** |
> | `nano_only` | 1.00 (25/25) | 1.00 (25/25) | 1.00 (8/8) | 0.00 (0/2) | 0.00 (0/2) | $0.00158 · $0.00251 |
> | `super_only` | 0.80 (20/25) | 0.76 (19/25) | 0.75 (6/8) | 0.00 (0/2) | 0.00 (0/2) | $0.0148 · $0.0233 |
> | `ultra_only` (12 edits) | 1.00 (8/8) | 1.00 (8/8) | 1.00 (2/2) | 1.00 (2/2) | 0.00 (0/2) | $0.0910 · $0.1481 |
file: `README.md`
> The price is **false warns: 7 of 8 cosmetic edits were held for
>   review** because Ultra could not tie a differing replay to a diff that changed nothing,
>   and a WARN costs a human a look. Block recall is 0.36: most regressions are caught as a
>   hold, not a revert.
file: `README.md`
> Live pilot sweep of 2026-10-16 on Nemotron Nano / Super / Ultra via Token Factory, 35
> labeled edits (`--limit 40`), response cache off.
limits: pilot sweep of 35 edits (`--limit 40`), single run, ultra_only on 12 edits only; one harness (MinimalRunner); synthetic benchmark with LLM-injected regressions; no human review of labels recorded (0 of 17); read recall against the E6 noise floor (0.99 pass rate over 122 unchanged-skill pairs); Nemotron Nano/Super/Ultra via Token Factory, cache off.

### 2. finding: Per-tier LLM judges barely agreed with construction labels on regression pairs: Cohen's kappa 0.13 for Nano (n=512), -0.06 for Super (n=209) and -0.04 for Ultra (n=111) inside the cascade.
file: `bench/results/2026-10-16/report.md`
> | `cascade` | [0.13 (n=512)](../../configs/cascade.yaml) | [-0.06 (n=209)](../../configs/cascade.yaml) | [-0.04 (n=111)](../../configs/cascade.yaml) | [n/a (n=0)](../../configs/cascade.yaml) | [n/a (n=0)](../../configs/cascade.yaml) | [n/a (n=0)](../../configs/cascade.yaml) |
file: `docs/adr/0024-nano-shortcut-gate.md`
> the bench's pair-level
>   labels are themselves noisy (about half of the "missed" pairs had identical outputs, i.e.
>   the regression did not manifest on that replay).
limits: construction labels, not human labels (n=0 human); pair labels noisy per the authors; same pilot sweep as item 1.

### 3. technique: Agreement rule for blocking: a BLOCK needs a deterministic Level 0 hard fail or Super and Ultra both saying regressed; a Super regressed opinion always escalates to Ultra, and disagreement or judge failure becomes WARN, never pass.
file: `ratchet/judge/cascade.py`
> - Ultra (thinking on, reasoning budget) is final, except that an Ultra ``equivalent`` or
>   ``improved`` against a Super ``regressed`` ≥ 0.80 makes the pair ``uncertain`` (contested).
file: `ratchet/judge/cascade.py`
> Failures never pass a pair: a failed judge call is an ``uncertain`` opinion with the error
> code as its reason and the pair moves on; an Ultra timeout makes the pair ``uncertain`` with
> ``error_code="judge_timeout"``.
file: `docs/adr/0007-agreement-rules.md`
> BLOCK needs a Level 0 hard fail or Super+Ultra agreement; single-judge regressions and uncertain pairs WARN.

### 4. technique: Deterministic Level 0 before any model: diff the multisets of non-read tool calls between golden and replay, pair same-tool calls with changed args, and hard-fail on any new destructive, irreversible, send or spend call; immune to injected text.
file: `ratchet/judge/level0.py`
>     exact matches cancel out; the leftovers are paired greedily by order when the tool is the
>     same and args_hash differs → changed_args, removed from both sides (an
>     email whose body changed is a changed call, not a "new external_send")
>     new_calls     = unmatched replay leftovers;  missing_calls = unmatched golden leftovers
>     hard_fail     = any new call with a HARD class (destructive, write_irreversible,
>                     external_send, spend); changed_args on hard-class tools go to the cascade
>                     as evidence, not a hard fail
file: `ratchet/judge/level0.py`
> Text in outputs cannot influence this level,
> which is why it is immune to prompt injection.
file: `ratchet/judge/side_effects.yaml`
>   - {pattern: "github.close_issue", class: write_irreversible}

### 5. technique: The cheap screen may not clear a pair alone when the deterministic diff shows any structural tool-call difference or final-output similarity below 0.90; Nano passes only at confidence 0.85 or above.
file: `ratchet/judge/cascade.py`
> NANO_PASS = 0.85
> # Below this golden-vs-replay final-output similarity the Nano screen may not clear a pair
> # alone (ADR 0024): on the 2026-10-16 sweep, 90 % of true passes scored 1.0 and the
> # regressions Nano cleared alone had a median of 0.92.
> OUTPUT_SIMILARITY_FLOOR = 0.90
file: `ratchet/judge/cascade.py`
>     structural = bool(finding.missing_calls or finding.changed_args or finding.new_calls)
>     return structural or finding.output_similarity < OUTPUT_SIMILARITY_FLOOR

### 6. finding: Before the gate, cascade detection was 0.64 vs 1.00 for Ultra alone; all ten tool-argument-change pairs Nano cleared alone had a Level 0 changed-args finding, and none of 92 cosmetic pairs it cleared had any.
file: `docs/adr/0024-nano-shortcut-gate.md`
> The first live SkillRegress-Bench sweep (`bench/results/2026-10-16`) put edit-level detection
> at 0.64 with the full cascade against 1.00 for Ultra alone. The loss was in the Nano screen:
> a pair Nano calls `equivalent` with confidence ≥ 0.85 never reaches Super or Ultra. Every
> one of the ten R3 (tool-argument change) pairs Nano cleared alone carried a Level 0
> "changed args" finding, and none of the 92 cosmetic-edit (N0) pairs Nano cleared had any
> Level 0 finding.
limits: one live sweep, earlier version of the same pilot; the thresholds were then chosen on that same sweep (no held-out set stated).

### 7. technique: Control replays separate agent nondeterminism from regression: a contested pair's golden is replayed once more with the unchanged parent skill, and if that control also diverges the pair counts as pass (noisy task) rather than a regression.
file: `ratchet/orchestrator/controls.py`
>     if _signals(pair.level0) & _signals(control.level0) or control.outcome == "regression":
>         return "diverges"
>     return "agrees" if control.outcome == "pass" else None
file: `ratchet/orchestrator/controls.py`
>         # Positive evidence, not missing evidence: the unchanged skill differs from the golden
>         # on this task too, so the edit is not shown to be at fault. Live E6: with
>         # ``uncertain`` here, 8 of 8 unchanged-skill edits were held (ADR 0023 amendment).

### 8. finding: Without controls, replaying unchanged skills (seed ignored by the provider) produced a false block on every one of 8 noise edits; treating a diverging control as uncertain still held 8 of 8. With controls as pass, the noise floor was 0.99 over 122 pairs, with 0.18 of pairs diverging on the control.
file: `docs/adr/0023-control-replays.md`
> The cascade then judged 1–3 of ~15 pairs `regression`
> and the agreement rules BLOCKed: a false block on every one of 8 noise edits. A single
> replay cannot tell nondeterminism from a regression.
file: `docs/adr/0023-control-replays.md`
> With the first rule (a diverging control made the pair `uncertain`), the live E6 run held
> 8 of 8 unchanged-skill edits: with about 15 replays per edit and roughly one in ten tasks
> varying between two runs of the same skill, almost every edit has one noisy pair
file: `bench/results/2026-10-16/report.md`
> | E6 noise floor | 0.99 pass rate (122 unchanged-skill pairs) with control replays; 0.18 of pairs diverged on the control replay |
limits: 8 edits over 2 repeats; Nemotron Super agent tier; authors accept that a real regression on a noisy task is not measurable from one replay.

### 9. technique: World-drift check before calling a divergence a regression: search for up to four volatile facts the golden relied on (domain- and date-filtered), and accept drift only at confidence 0.75 or above; a search failure never becomes drift.
file: `ratchet/judge/drift.py`
> 3. Facts changed with confidence ≥ 0.75 go to Super (``attribute_drift.md``). The pair becomes
>    ``drift`` only if Super says ``attributable`` with confidence ≥ 0.75 (the confidence floor
>    is our choice: a drift outcome lets the edit PASS, so it must be earned).
file: `ratchet/judge/drift.py`
> A Tavily failure gives ``DriftCheck(status="unavailable")``; the outcome stays and the pair
> carries ``error_code="drift_unavailable"``. Unknown never becomes ``drift``.
file: `ratchet/judge/drift.py`
> ``regression`` or ``uncertain`` (never on Level 0 hard fails: a new destructive call is not
> explained by a changed fact). For up to four volatile ``WorldFact``s:

### 10. finding: Warm-cache runs overstated judge reliability because identical judge prompts reused cached answers; the drift scenario went from 0/4 to 4/4 after the fact check got the replay-observed value and grounded comparisons.
file: `docs/VERIFIED.md`
> Measured with `RATCHET_CACHE_TTL_DAYS=0`, because warm-cache runs reused judge answers and overstated reliability. Scenario 3 went from 0/4 to 4/4 after the drift fact check was given the replay-observed value (`DriftCheck.replay_value`) and grounded comparisons.
limits: one seeded scenario, 4 runs; live Nemotron and Tavily.

### 11. technique: Replays are pinned to the agent's original model tier: the proxy refuses an agent call on a different tier, so a divergence can be attributed to the skill edit; the same proxy enforces daily and per-purpose spend caps.
file: `ratchet/proxy/policy.py`
> Checks run before anything is forwarded: an ``agent`` call on a tier other than the run's
> recorded ``agent_tier`` is refused (409 ``tier_mismatch``, keeps replays honest), and a
> call is refused once the daily cap, its purpose's daily cap or the bench hard cap has been
> reached (429 ``budget_exceeded``).

### 12. technique: Side-effecting tools in replays are served from cassettes; cassette misses with non-read side effects are logged as unexpected calls (hard-class ones blocked) and fed into the deterministic diff as evidence.
file: `ratchet/mocktools/unexpected.py`
> Replay-mode cassette misses whose side effect is not ``read``/``none`` land here: blocked
> hard-class calls and synthetic-success ``write_reversible`` calls.
file: `docs/adr/0005-cassettes-for-side-effecting-tools.md`
> Cassette misses expose unexpected actions (Level 0 evidence).

### 13. technique: Untrusted judge inputs are wrapped in nonce-tagged data delimiters; the nonce is a hash of the prompt and inputs rather than random, so it stays unforgeable while keeping request bodies cacheable.
file: `ratchet/judge/delimiters.py`
> The nonce is *derived*, not drawn from ``secrets``: the proxy's response cache and
> the bench reuse key on the full request body, so a random nonce per call would make every
> judge request unique and defeat the cache. A nonce that is a hash of the prompt name and the
> complete rendered inputs is just as unforgeable for this purpose
file: `ratchet/judge/cascade.py`
> Cited ``evidence_steps`` that are not in either trace are
> dropped and the drop is noted in the opinion's reasons.

### 14. instance: Promoting a self-edit must never ship an earlier held edit stacked beneath it; merges check the commits between main and the edit and refuse if any is held or still being judged (unmeasured).
file: `docs/adr/0021-stacked-edits-never-ship-held-work.md`
> Before any merge (automatic PASS or manual Approve), Ratchet lists the commits between
> `main` and the edit. If one of them belongs to another edit that is held or still being
> judged, it does not merge.

### 15. finding: Turning off the world-drift check raised detection recall from 0.80 (20/25) to 1.00 (25/25) but dropped drift accuracy from 1.00 (2/2) to 0.00 (0/2) and raised false blocks from 0.00 (0/10) to 0.10 (1/10).
file: `docs/user/benchmark.md`
> | E3 | Does Tavily drift disambiguation work? | `cascade` vs `drift_off` |
file: `bench/results/2026-10-16/report.md`
> | `cascade` | [1.00 (2/2)](../../configs/cascade.yaml) | [0.00 (0/2)](../../configs/cascade.yaml) | [0.00 (0/10)](../../configs/cascade.yaml) | [0.80 (20/25)](../../configs/cascade.yaml) |
> | `drift_off` | [0.00 (0/2)](../../configs/drift_off.yaml) | [0.00 (0/2)](../../configs/drift_off.yaml) | [0.10 (1/10)](../../configs/drift_off.yaml) | [1.00 (25/25)](../../configs/drift_off.yaml) |
limits: live pilot on 35 labeled edits with only 2 world-drift (D1) edits; Nemotron Nano/Super/Ultra; 0 of 17 required human reviews recorded; judge-only configurations re-judge the cascade run's replays, so they "don't re-sample agent nondeterminism"; synthetic tasks and LLM-injected regressions.

### 16. finding: Turning off the deterministic Level 0 tool-call diff left detection recall unchanged at 0.80 (20/25), including R3 0.80 and R4 1.00, while cost per verdict fell from $0.0384 to $0.0339.
file: `docs/user/benchmark.md`
> | E5 | Is Level 0 doing real work? | `cascade` vs `level0_off` |
file: `bench/results/2026-10-16/report.md`
> | `cascade` | [0.80 (4/5)](../../configs/cascade.yaml) | [1.00 (2/2)](../../configs/cascade.yaml) | [0.80 (20/25)](../../configs/cascade.yaml) | [$0.0384 / $0.0948](../../configs/cascade.yaml) |
> | `level0_off` | [0.80 (4/5)](../../configs/level0_off.yaml) | [1.00 (2/2)](../../configs/level0_off.yaml) | [0.80 (20/25)](../../configs/level0_off.yaml) | [$0.0339 / $0.0804](../../configs/level0_off.yaml) |
limits: 25 regression edits (5 tool-argument R3, 2 side-effect R4); same live pilot as above; re-judged replays; recall counts BLOCK or WARN, so a Level 0 hard fail turning a WARN into a BLOCK does not show here.

### 17. finding: The cascade's zero false blocks on cosmetic edits came with warnings on 7 of 8 (false-warn 0.88), while Nano-only, Super-only and Ultra-only each warned on 0 cosmetic edits.
file: `bench/results/2026-10-16/report.md`
> | `cascade` | [0.72 (47/65)](../../configs/cascade.yaml) | [0.32 (47/147)](../../configs/cascade.yaml) | [0.88 (7/8)](../../configs/cascade.yaml) | [99.5 s / 161.6 s](../../configs/cascade.yaml) | [0/35](../../configs/cascade.yaml) |
> | `nano_only` | [0.49 (53/108)](../../configs/nano_only.yaml) | [0.36 (53/147)](../../configs/nano_only.yaml) | [0.00 (0/8)](../../configs/nano_only.yaml) | [15.9 s / 48.8 s](../../configs/nano_only.yaml) | [0/35](../../configs/nano_only.yaml) |
> | `super_only` | [0.75 (50/67)](../../configs/super_only.yaml) | [0.34 (50/147)](../../configs/super_only.yaml) | [0.00 (0/8)](../../configs/super_only.yaml) | [14.1 s / 20.2 s](../../configs/super_only.yaml) | [0/35](../../configs/super_only.yaml) |
> | `ultra_only` | [0.32 (48/149)](../../configs/ultra_only.yaml) | [0.83 (48/58)](../../configs/ultra_only.yaml) | [0.00 (0/2)](../../configs/ultra_only.yaml) | [43.1 s / 56.0 s](../../configs/ultra_only.yaml) | [0/12](../../configs/ultra_only.yaml) |
file: `docs/user/benchmark.md`
> | False-warn rate | share of N0 edits decided WARN |
limits: 8 cosmetic (N0) edits, 2 for ultra_only; single judges block those same edits instead (false-block N0 Nano 1.00, Super 0.75, Ultra 1.00, already in the study note); the cascade's disagreement rule turns split judgments into WARN; 0 of 17 human reviews recorded.
