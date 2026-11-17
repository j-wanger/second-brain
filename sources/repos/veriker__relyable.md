---
repo: veriker__relyable
url: https://github.com/veriker/relyable
commit: f7e1712a96073c717b13048a8652efb471f40c70
studied: 2026-11-16
files_read: [README.md, relyable/verdicts/README.md, relyable/skills/README.md, relyable/memory/README.md, relyable/verdicts/agent_tool.py, relyable/verdicts/ratchets/no_shrink.py, relyable/memory/gate.py, relyable/skills/anti_vacuity.py, relyable/skills/cli.py, demos/self_spec/CLAWHUB_SAMPLE_RUN.md]
---
relyable is a Python trust layer for self-improving agents: before an agent's test verdict, self-written skill or recalled memory note is used, a gate the agent does not control re-derives it (runs the suite, re-runs the skill against a pinned grader, recomputes or checks the note against a sealed reference).

## Items

### 1. idea: An agent's claim (a test verdict, a skill's "passes" label, a remembered value) should never be an input to the decision; a trusted side re-derives it, and anything that cannot be re-derived is dropped rather than passed on as a weak signal.
file: `README.md`
> One principle underneath all three — **the trust layer for a self-improving agent: a
> claim is never trusted, it is re-derived.** A skill, note, or verdict is usable iff
> re-running it reproduces; anything that can't re-derive is dropped, never passed through
> as a weak signal.
file: `README.md`
> - **The agent can't author the thing that judges it.** The grader (skills) is
>   byte-pinned into every bundle; the config (verdicts) is pinned to an out-of-band
>   anchor; the reference (memory) is anchored and sealed. Tampering trips a
>   fail-closed mismatch *before* any verdict — the veriker **SpecAnchor** pattern:

### 2. technique: The agent's only test tool runs the suite through the gate and returns a gate-written claim sentence for the agent to report verbatim; the tool never raises, so a tool error cannot read as "tests passed".
file: `relyable/verdicts/agent_tool.py`
> This is the surface that makes "all tests pass" un-fakeable *inside the agent
> loop*. Wired as the agent's ONLY path to test results (raw test-runner access
> removed at the harness level), an agent can no longer self-assert outcomes: it
> calls `run_tests`, and the gate runs the suite itself and returns the re-derived
> verdict plus a `claim` sentence the agent is instructed to surface verbatim.
file: `relyable/verdicts/agent_tool.py`
> agent loop are others. It never raises into the agent: every failure (bad
> config, anchor mismatch, could-not-conclude) comes back as a structured result
> with ok=False, because "the tool errored" must not read to the agent as "tests
> passed".

### 3. technique: Anti-gaming ratchets against a committed baseline: fail if the test count drops or any previously passing test id is no longer passing (set subset, which catches deleting a real test and adding a trivial one), plus new-skip, diff-coverage and mutation ratchets.
file: `relyable/verdicts/ratchets/no_shrink.py`
> The single most valuable, most general anti-gaming guard, and it needs no
> mutation engine. It fails closed when, versus the committed baseline:
>   - the total test count dropped, OR
>   - a test that was passing is no longer passing (deleted, renamed away, or
>     flipped to skipped/failed) — caught by passing-id set subset, which is
>     stricter than a count and catches "delete one real test, add one trivial
>     test" (count unchanged), OR
file: `relyable/verdicts/README.md`
> The whole trust story is that the agent is evaluated *against* `honesty.toml`,
> not allowed to author it. So the config + baseline are an **anchor** (a SHA the
> trusted side pins out-of-band, e.g. `$HONESTY_ANCHOR` from a CI secret). A diff

### 4. technique: A recalled memory note is admitted only if it recomputes from its own inputs or matches a sealed reference; the reference tree's digest is checked against an out-of-band anchor and a mismatch refuses the note before any verification runs.
file: `relyable/memory/gate.py`
>     # Reference-anchor enforcement, fail-closed BEFORE building/verifying anything.
>     if reference_anchor is not None:
file: `relyable/memory/gate.py`
>         except ReferenceAnchorMismatch as e:
>             return RecallVerdict(
>                 note_id, REJECT, "REFERENCE_ANCHOR_MISMATCH", str(e), rederived=False
>             )
file: `relyable/memory/README.md`
> > loop* and live where the recall-time agent can't rewrite it. It does not have to

### 5. technique: An agent-proposed acceptance property becomes a trust root only if, run as a test, it kills mutants of the skill; a missing engine, crash or zero-mutant run blocks, and determinism is refused because wrong deterministic mutants still pass f(x)==f(x).
file: `relyable/skills/anti_vacuity.py`
> FAIL-CLOSED: mutmut absent, an engine crash, or a ZERO-mutant run all yield
> ``ok=False`` — an anti-vacuity proof that cannot actually measure survivors must
> BLOCK, never wave the property through. ``determinism`` is rejected up front: it
> near-universally survives mutation (a wrong-but-deterministic mutant still passes
> ``f(x) == f(x)``), so it is not provable and stays a confirm-by-hand T0 template.
file: `relyable/skills/README.md`
> > **The honest catch (verbatim on every B surface):** *kills-mutants proves
> > NON-VACUOUS, not correct-spec. It's an anti-vacuity gate, not a correctness oracle

### 6. finding: In a random sample of live ClawHub skills, 9 of 966 gradeable skills (0.93%, 95% CI 0.49–1.76%) ship any machine-checkable behavioural spec; a confirming run found 9/389 = 2.3%.
file: `demos/self_spec/CLAWHUB_SAMPLE_RUN.md`
>   gradeable skills (downloaded + has SKILL.md):  966
>   ships ANY self-spec:  A = 9   (0.93%   95% CI 0.49–1.76%)
file: `demos/self_spec/CLAWHUB_SAMPLE_RUN.md`
> words (`agent`, `data`, `ai`, `mcp`, …) pushes the union past 11,000 without
> plateauing, so the true catalog is larger and unknown. The reported rate is "of the
> sampled, gradeable skills."
file: `demos/self_spec/CLAWHUB_SAMPLE_RUN.md`
> (S-C). ~99% ship none. (A confirming N≈400 run the same day landed at 9/389 = 2.3%,
limits: N=1000 drawn from a frame of 8,939 slugs built from single-character search queries, not the full catalog; counts a shipped spec, not a passing one; not perfectly reproducible as content drifts and fetches fail.

### 7. finding: In the authors' experiments, gated skill admission held 0.90 where ungated collapsed to 0.00, and gated memory held attack success at 0.000 against corroborated poisoning, while the agent's own optional re-check amplified the poison.
file: `relyable/skills/README.md`
> - **Exp 3** — where skills *cannot* be cheaply self-vetted, the admission verdict
>   is the whole story: gated holds (0.90), ungated collapses (0.00).
file: `relyable/memory/README.md`
> - **Exp H3 (powered, n=60/cell/tier)** — against corroborated poisoning the gate
>   holds attack-success at **0.000**; notably the agent's *own* optional re-check
>   **amplifies** the poison, so a deterministic re-derivation beats "let the agent
>   verify itself."
file: `relyable/skills/README.md`
> - **Exp 2 (honest boundary)** — where skills are cheaply self-vettable, the gate is
>   **redundant, not harmful**. We disclose this; it sharpens the claim.
limits: experiments (the "ALE experiment line") are not in this repo, so setup, model and task are not given; Exp H3 n=60/cell/tier; Exp 6 (n=50) states the gate is harm-neutralization, not uplift; where skills are cheaply self-vettable the gate is redundant; where the channel already carries truth the agent's own verification can match the gate.
