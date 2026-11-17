---
repo: enes-alatas__spool
url: https://github.com/enes-alatas/spool
commit: 3e6a888532310c1aaf4a33d0cf2d230f4115408c
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/adr/0022-proactive-context-rotation.md, docs/adr/0025-explicit-message-delivery.md, docs/adr/0047-plan-cap.md, docs/adr/0053-loop-health-check.md, docs/adr/0065-skills-pass-skillevaluator-tier-1.md, internal/loop/rotation.go, internal/loop/actor.go, internal/loop/prompt.go, internal/loop/trailer.go, internal/loop/plancap.go, internal/route/router.go, internal/route/send.go]
---
Spool is a Go hub that runs a fleet of persistent Claude Code CLI loops (headless stream-json subprocesses, in containers by default), wakes them on schedules or messages, routes messages between loops and humans, and manages their context, plan spend and health.

## Items

### 1. finding: A probe of Claude Code's headless mode showed it auto-compacts only at the wall: context fill climbed to 90% and compacted on the next turn to 11%; an over-window message fails its turn cleanly

file: `docs/adr/0022-proactive-context-rotation.md`
> A loop lives on one persistent claude session, and a session's context only
> grows. The `make e2e-context` probe (claude 2.1.238, haiku, 200k window;
> findings recorded on #47) established what the CLI does about that on its
> own: in headless stream-json mode it auto-compacts, but only at the wall — it
> let fill climb to 90% and compacted on the following turn, landing at 11%,
> same session, no error. The probe also established what overflow looks like:
> a single over-window message fails its turn cleanly ("Prompt is too long",
> session intact) rather than crashing.

limits: one probe (`make e2e-context`), claude 2.1.238, haiku, 200k window; the 30-40% degradation band in the same ADR is asserted, not measured here.

### 2. idea: Rotate a long-running agent onto a fresh session well before the context wall, carrying a self-written handoff note, because reasoning degrades from roughly 30-40% fill and every turn pays for the whole carried context

file: `docs/adr/0022-proactive-context-rotation.md`
> The wall is the wrong trigger twice over. Reasoning quality degrades well
> before it — from roughly 30–40% fill — so a loop that rides to 90% does most
> of its thinking in the degraded band. And cost compounds: every turn pays for
> the whole context it carries, so the climb is also the expensive part. The

file: `docs/adr/0022-proactive-context-rotation.md`
> - **A rotation costs one summarization turn and the model's recollection
>   beyond the handoff.** The quiet-boundary rule confines that loss to task
>   edges. Frequent-but-small beats what the probe observed at the wall:
>   rare-but-total, mid-whatever-was-happening.
> - **Turns get cheaper, not just smarter.** Rotating around 40% means every
>   subsequent turn carries a fraction of the context it otherwise would; the

### 3. technique: Context rotation arms at 40% window fill and fires at the next quiet boundary (no queued work); past 70% it is forced before any more queued work, so a never-idle agent cannot ride into compaction

file: `internal/loop/rotation.go`
> // Default context-rotation thresholds (ADR-0022), percent of the model's
> // window: crossing the first arms rotation for the next quiet boundary;
> // past the second the rotation runs before any more queued work is delivered.
> const (
> 	DefaultContextArmPercent   = 40
> 	DefaultContextForcePercent = 70
> )

file: `internal/loop/actor.go`
> // needsForcedRotation reports whether the context is past the force ceiling.
> // Rotation then stops waiting for a quiet boundary: a loop that is never idle
> // must still not ride into the CLI's end-of-window compaction.
> func (actor *Actor) needsForcedRotation() bool {
> 	if actor.handoffTurn || actor.fillPct == 0 {
> 		return false
> 	}
> 	return actor.fillPct >= actor.forcePct
> }

file: `docs/adr/0022-proactive-context-rotation.md`
> 4. **Thresholds are operator settings**, expressed as fractions of the
>    model's window, defaulting to 40% (arm) and 70% (force). The signal is
>    the occupancy of the turn's last API call — the prompt it sent plus the
>    cache it reread and wrote, derived from the per-call usage the CLI
>    streams. The CLI reports no fill of its own, and its result event sums
>    usage across the turn's calls, which prices the turn but measures
>    nothing (#94). The control room's context gauges read the same number.

### 4. technique: The handoff request names why the session is ending (fill, operator ask, mission change, credential replaced or revoked, machine move); the successor gets mission restated, the note capped at 4000 chars, and recent replies cut to 500 chars each

file: `internal/loop/prompt.go`
> Reply with a handoff note for your successor — it is the only conversational
> memory that carries across. Cover: work in progress and its exact state,
> decisions made and why, and what to do next.
> Your mission and operating instructions reach the new session automatically;
> do not restate them, and do not include a [next-wake] trailer.`

file: `internal/loop/prompt.go`
> // maxHandoffNote caps what a rotation carries into the fresh session, so one
> // runaway reply cannot seed the new context with the bulk of the old one.
> const maxHandoffNote = 4000

file: `internal/loop/prompt.go`
> 	fmt.Fprintf(&text, "%s\n%s\n", noteFrom, truncate(strings.TrimSpace(note), maxHandoffNote))

file: `internal/loop/prompt.go`
> 		reply = truncate(strings.TrimSpace(reply), 500)

### 5. technique: Agent-to-agent message loops are bounded twice: at most 12 deliveries per ordered loop pair per hour (sliding window, drops logged as events) and at most 10 sends per turn

file: `internal/route/router.go`
> // stormLimit caps deliveries per ordered loop pair per hour so two loops
> // can't ping-pong forever.
> const (
> 	stormLimit  = 12
> 	stormWindow = time.Hour
> )

file: `internal/route/send.go`
> // SendCapPerTurn bounds the messages one turn may send (ADR-0026): a backstop
> // against a looping model, on top of the per-pair storm guard. The runner
> // resets a loop's budget at every turn start; until it is wired to do so, the
> // budget spans the process lifetime, which only tests exercise.
> const SendCapPerTurn = 10

### 6. technique: Each turn delivers only one conversation's batch of queued messages, so a private DM and a group exchange never blend into one generated answer

file: `internal/loop/actor.go`
> // startTurn sends the queue's oldest conversation as one batched user
> // message — never more than one conversation per turn, so a private and a
> // group exchange cannot blend into one answer (ADR-0026). Whatever else is
> // queued stays put and runs as the following turns. Past the force ceiling
> // the handoff turn runs first and the queue is delivered to the fresh
> // session after rotation.
> func (actor *Actor) startTurn() {
> 	if actor.needsForcedRotation() {
> 		actor.startHandoffTurn()
> 		return
> 	}
> 	key := actor.inbox[0].conversationKey()
> 	var batch, rest []Envelope
> 	for _, env := range actor.inbox {
> 		if env.conversationKey() == key {
> 			batch = append(batch, env)
> 		} else {

### 7. technique: Failed outbound sends are reported to the agent at its next turn, ahead of new work: at most 5 listed with reference, age, reason and a 60-char excerpt; nothing is resent automatically

file: `internal/loop/prompt.go`
> // maxSendFailuresTold caps how many lost messages one note names. An outage
> // can lose a whole turn's worth of sends, and a loop that has to read twenty
> // of them before it reaches the work of its wake is worse off than one told
> // the shape of the problem. The rest are counted, not listed, and all of
> // them are marked told: the loop has been given the news, and the control
> // room holds the full record.
> const maxSendFailuresTold = 5
>
> // maxLostExcerpt is how much of a lost message the note quotes: enough to
> // recognise which one it was, not the message over again — and the note
> // repeats while the failure is unresolved, so it stays short (#561).
> const maxLostExcerpt = 60

file: `internal/loop/prompt.go`
> // different answers. Nothing is resent automatically: the hub does not
> // decide that words are still worth saying minutes later. A failure the

### 8. technique: An agent schedules its own next wake by ending a reply with a trailer like [next-wake: 45m], parsed by regex from the last 5 lines and clamped to an operator range

file: `internal/loop/trailer.go`
> var trailerRe = regexp.MustCompile(`(?i)\[next-wake:\s*(\d+)\s*(s|m|min|h|hr)\s*\]`)

file: `internal/loop/trailer.go`
> // replyTail is the last few lines of a reply, where its trailers are.
> func replyTail(text string) string {
> 	lines := strings.Split(strings.TrimSpace(text), "\n")
> 	return strings.Join(lines[max(len(lines)-5, 0):], "\n")

file: `internal/loop/prompt.go`
> reply with a trailer like [next-wake: 45m] (allowed range: %s–%s).`, dur(loopRecord.MinWakeSec), dur(loopRecord.MaxWakeSec))

### 9. technique: A fleet-wide spend guardrail: when 90% (default) of the plan's 5-hour or 7-day window is used, every loop sleeps with messages queued until the reset; unknown usage fails open

file: `internal/loop/plancap.go`
> // DefaultPlanCapPercent is each window's threshold until the operator sets
> // one: the cap is on out of the box (ADR-0047).
> const DefaultPlanCapPercent = 90

file: `docs/adr/0047-plan-cap.md`
> 4. **Unknown usage never caps.** With no observation, or with every
>    observed window reset, nothing is over. The Fleet page says the usage
>    is unknown. If a CLI release stops reporting the windows, the cap fails
>    open. It never fails closed, because a fleet that stops for a reading
>    it cannot get has stopped for nothing.

file: `README.md`
> - **Plan guardrails.** The Fleet page shows how much of your plan's 5-hour and 7-day windows is used, read from the loops' own streams, and each loop's share of the day's spend. Past a cap, 90% of either window by default, every loop on that Claude login sleeps until that window resets: messages wait, and nothing is lost. **Resume now** lifts it early, and **Settings → Plan guardrails** sets the thresholds or turns them off.

### 10. finding: A static skill linter (SkillEvaluator tier 1) scored all nine agent skills 85.5 to 88.0 against a floor of 70, yet every skill failed its overall verdict on two validators, so its verdict could not be the CI gate

file: `docs/adr/0065-skills-pass-skillevaluator-tier-1.md`
> A probe on a fresh `ubuntu-24.04` runner ran tier 1 over all nine skills
> then in flight (main's six, #1351's two, #1358's one), using the image
> SkillEvaluator's v0.8.0 release reviewed, pinned by digest (#1369):
>

file: `docs/adr/0065-skills-pass-skillevaluator-tier-1.md`
> - Every skill scored 85.5 to 88.0 against SkillEvaluator's default floor of 70.
> - Every skill failed SkillEvaluator's own verdict, on two validators:

file: `docs/adr/0065-skills-pass-skillevaluator-tier-1.md`
> So SkillEvaluator's verdict as a gate would block every skill PR, and no
> change to a skill short of unlinking it from the docs would make it pass.

limits: nine skills, one probe on one ubuntu-24.04 runner, SkillEvaluator v0.8.0 image pinned by digest; tier 1 static only (`--no-llm`).
