---
repo: EveryInc__compound-engineering-plugin
lens: coverage
---
## Items

### instance: compound-engineering's ce-plan skips the blocking scope confirmation only for Lightweight plans with no call-outs; Standard and Deep plans always ask, since a short summary over many silent decisions invites rubber-stamping (unmeasured)
file: `skills/ce-plan/references/synthesis-summary.md`
> The auto-proceed path (announce without waiting for user confirmation) applies only when **plan depth is Lightweight AND there are no call-outs**. For Standard or Deep plans, always ask for confirmation even when there are no call-outs — the plan's substance is what calls for the checkpoint, not how much dialogue preceded it. A Deep plan with rich silent decisions and a 1-3 line summary is exactly the case where rubber-stamping is most likely; the explicit confirmation request gives the user a real chance to push back before research or plan-write proceeds.
decision: map/1 (condition): The premise check before agent work is skipped only for light, uncontested work; depth of the work, not dialogue length, sets whether the person checks the premise.

### instance: compound-engineering's Codex delegation plan falls back from delegating units to local execution after 3 consecutive delegation failures, treats a partial result as a handoff, and resets the counter on success (unmeasured)
file: `docs/plans/2026-03-31-001-feat-codex-delegation-plan.md`
> - R18. Circuit breaker: 3 consecutive failures -> standard mode fallback
file: `docs/plans/2026-03-31-001-feat-codex-delegation-plan.md`
> - **Circuit breaker resets on success, persists across units:** A successful delegation resets the counter to 0. Consecutive failures accumulate across units within a single plan execution. If delegation keeps failing, it's likely environmental (codex auth, model issues), not unit-specific.
decision: map/1 (supports): A delegated mode drops a rung on repeated measured failure, as the idea's demotion rule does for standing loops.

### finding: In compound-engineering's judged evals of plan confirmations, salience-only rules let Claude's needs-code items on brainstorm-sourced plans rise from 2 to 6; adding 'name effects, not mechanisms' brought it to 1 in a 4-conversation check
file: `docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md`
> - **Salience alone.** On brainstorm-sourced plans, Claude's needs-code items rose from 2 to 6 (Stripe idempotency keys, Kubernetes CronJob concurrency, wrapper changes, test fakes). Mechanism does change the plan, so it passed the salience test. Adding the effect-not-mechanism sentence brought the count to 1 in a 4-conversation check.
file: `docs/solutions/skill-design/confirmations-filter-by-salience-not-length-caps.md`
> **4. Name effects, not mechanisms (ce-plan).** `skills/ce-plan/references/synthesis-summary.md:56`: "Name each decision by its effect on what the user gets, not by its mechanism ("a rerun can't charge an invoice twice", not "idempotency keys")."
limits: Simulated-user persona with a blind grader; Claude host; the 1 is from a 4-conversation check; one scenario family (dunning/charging); author-run evals.
decision: verification/8 (condition): Plans shown to people should state decisions as effects at the top, not low-level mechanisms; a salience filter alone lets low-level decisions back in.

### instance: Compound Engineering's implementation loop has the test writer turn vague plan scenarios into named inputs and expected outcomes before writing tests, and forbids adding scenario categories the unit does not build (unmeasured)
file: `skills/ce-work/references/implementation-loop.md`
> **Test Scenario Completeness** — Tests prove the behavior the unit builds. Before writing tests for a feature-bearing unit, make any vague plan scenario concrete (e.g., "validates correctly" becomes named inputs and expected outcomes) from the unit's Goal and Approach. A scenario category the plan left out is not a gap to fill: do not add scenarios for failure handling, validation, or edge cases the unit does not build, and do not build handling so that such a scenario can exist. Draw from these categories where the unit has them: happy path; edge cases in inputs the unit really receives; error paths for failure handling the unit builds; integration across a layer the unit changes, exercised without mocks.
decision: verification/9 (condition): Plan-first with a limit: list concrete inputs and expected values first, but only for categories the unit implements, not a fixed category checklist.
