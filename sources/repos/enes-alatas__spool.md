---
repo: enes-alatas__spool
url: https://github.com/enes-alatas/spool
commit: 3e6a888532310c1aaf4a33d0cf2d230f4115408c
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, AGENTS.md, docs/adr/0022-proactive-context-rotation.md, docs/adr/0025-explicit-message-delivery.md, docs/adr/0047-plan-cap.md, docs/adr/0053-loop-health-check.md, docs/adr/0065-skills-pass-skillevaluator-tier-1.md, internal/loop/rotation.go, internal/loop/actor.go, internal/loop/prompt.go, internal/loop/trailer.go, internal/loop/plancap.go, internal/route/router.go, internal/route/send.go, docs/adr/0001-plain-claude-cli-subprocesses.md, docs/adr/0009-three-tier-testing-fakeclaude.md, docs/adr/0015-agents-md-working-agreement.md, docs/adr/0023-message-visibility.md, docs/adr/0024-fleet-rules.md, docs/adr/0026-loop-sending-contract.md, docs/adr/0028-workstation-egress-allowlist.md, docs/adr/0042-pretooluse-hook.md, docs/adr/0044-login-check.md, docs/adr/0045-what-spool-defends-for-secrets.md, docs/adr/0055-an-edit-is-a-correction.md, docs/adr/0058-one-claude-login-through-the-claude-proxy.md, docs/adr/0059-cloud-loops-run-through-the-claude-cli.md, docs/adr/0064-loops-trace-to-an-operators-langfuse.md, docs/adr/0067-an-operators-agent-manages-the-hub-through-spool-mcp-with-a-scoped-token.md, docs/adr/0069-a-pull-request-from-outside-the-team-is-untrusted-input.md, cmd/fakeclaude/FIDELITY.md, docs/CONTAINMENT.md, docs/CONVENTIONS.md, docs/ARCHITECTURE.md, docs/VISION.md, docs/THREAT-MODEL.md, internal/httpapi/rules.go, internal/hook/hook.go, internal/claude/args.go, .claude/hooks/gh-body-guard.sh, .claude/settings.json, .claude/skills/review-pr/SKILL.md, internal/httpapi/mcpbroker.go, internal/redact/redact.go]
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

### 11. finding: A probe of Claude Code showed `--append-system-prompt` is fixed at session creation and ignored on `--resume` (the resumed model answered with the old marker), while `--model` and `--mcp-config` are re-read on every spawn; a fleet ran for days without a rule its operator had saved
file: `docs/adr/0001-plain-claude-cli-subprocesses.md`
> - **`--append-system-prompt` is fixed at session creation (#162).** It is
>   honoured when a session is created and ignored on `--resume`: a resumed
>   session runs the prompt it started with, however faithfully Spool re-passes
>   a newer one. The probe's resumed spawn passed `PROBE-MARKER-BETA` and the
>   model answered `PROBE-MARKER-ALPHA`. Seen in production first: a live
>   loop's process, spawned with the full `FLEET RULES` section in its
>   `--append-system-prompt` argument, was running a prompt from two days
>   earlier with no such section. Everything Spool resolves fresh per wake —
>   fleet rules (ADR-0024), the identity catalog (#45), any prompt text shipped
file: `docs/adr/0001-plain-claude-cli-subprocesses.md`
> - **`--model` is per-spawn.** The resumed spawn's `system/init` reported
>   `claude-sonnet-5` after a session created on haiku. A model change reaches
>   a running loop on its next wake, with no rotation needed.
> - **`--mcp-config` is per-spawn.** The resumed spawn's `system/init` listed
>   `beta` and not `alpha`: the server set comes from the config that spawn
>   passed. So a rotated hub MCP token (ADR-0026) reaches a loop on its next
file: `docs/adr/0001-plain-claude-cli-subprocesses.md`
> - **Not measured: `--effort`, `--add-dir`, `--permission-mode`.**
>   `internal/claude` re-passes them on every spawn like the three above, and
>   tier 2 cannot answer for them — `cmd/fakeclaude` consumes and ignores each
>   one, permissive in exactly the direction that would hide a pin. Do not
>   assume either way; record the answers here when someone measures them.
limits: one probe on 2026-09-18 on CLI 2.1.276 (the pinned TestedVersion was then 2.1.233); the ADR says nothing here is pinned behaviour and a version gap is a reason to re-measure; `--effort`, `--add-dir` and `--permission-mode` not measured.

### 12. technique: When a resumed agent's system prompt is stale, hash the freshly rendered prompt each wake; on a change, prepend a system note carrying the changeable sections whole and saying it overrides the old prompt, instead of rotating the session
file: `internal/loop/prompt.go`
> func StandingInstructionsPreamble(loopRecord *store.Loop, cat Catalog, rules []*store.FleetRule, spoolVersion string) string {
> 	var text strings.Builder
> 	text.WriteString("[system note · your standing instructions changed]\n\n")
> 	text.WriteString("These are current and replace what the system prompt at the top of this\n" +
> 		"session says; that prompt was written when the session started and cannot\n" +
> 		"be rewritten while it runs. Where the two disagree, this note wins. Other\n" +
> 		"parts of the prompt may have changed too and are not repeated here; the\n" +
> 		"whole of it catches up when your context next rotates.\n\n")
> 	text.WriteString(missionSection(loopRecord) + "\n\n")
> 	if section := FleetRulesSection(RulesFor(loopRecord.Team, rules)); section != "" {
> 		text.WriteString(section + "\n\n")
file: `internal/loop/actor.go`
> func (actor *Actor) reconcilePrompt(ctx context.Context, fresh bool, prompt Prompt) {
> 	hash := PromptHash(prompt.System)
> 	switch decidePrompt(fresh, actor.loop.PromptHash, hash) {
> 	case promptAdopt:
> 		actor.promptDelta = ""
> 		actor.setPromptHash(ctx, hash)
> 	case promptChanged:
> 		actor.promptDelta = prompt.StandingChange
> 		actor.promptHash = hash
> 	}
file: `docs/adr/0024-fleet-rules.md`
> Detection is a hash of the whole prompt, so nothing that changes goes
> unnoticed, and a burst of edits between two wakes costs one note rather than
> one each. The note carries the three sections that change outside a release
file: `docs/adr/0024-fleet-rules.md`
> **Rejected: rotating on a prompt change.** The obvious completion — arm a
> rotation under ADR-0022 whenever the prompt differs, so the system prompt
> catches up on its own — was built and measured, and costs more than it buys
> (operator ruling, 2026-09-18, recorded on #162). Every fleet change is a
> prompt change for every loop: adding a loop changes each existing loop's
> catalog, so one creation would rotate the whole fleet, a handoff turn each.
> It buys nothing for correctness, since the note has already bound the loop.

### 13. finding: A test double of the agent CLI that was more permissive than the real one (it re-read the system prompt on resume) kept two integration rows green for weeks on a real bug; the fix is a fidelity ledger marking each faked behaviour verified, partly or assumed
file: `docs/adr/0009-three-tier-testing-fakeclaude.md`
>   `internal/claude`'s TestedVersion) — protocol drift shows up as a fakeclaude update.
>
>   **Amendment (2026-09-28, #168):** "observed" is recorded rather than claimed.
>   `cmd/fakeclaude/FIDELITY.md` lists every CLI behaviour the fake models, and
>   for each one how a real `claude` was seen doing it (the build, the date, the
>   tier-3 run, probe or production record), or marks it assumed. #162 is why: the
>   fake re-read `--append-system-prompt` on `--resume`, the real CLI does not,
>   and two tier-2 rows stayed green on the difference for weeks. A PR that adds
>   or changes a fake behaviour adds or updates its line. A PR whose engine change
>   rests on an assumed or partly verified line runs the tier-3 check first, which
>   stays manual and asked for, as decided above.
> - Bugs found in tier 3 get a tier-2 regression reproducing them via fakeclaude.
file: `cmd/fakeclaude/FIDELITY.md`
> Tier 2 is only as strict as this fake. A fake more permissive than the real
> CLI turns a green row into a test of our own assumptions: #162 had two rows
> green on a system prompt the real CLI never re-reads on `--resume`. This file
> lists every CLI behaviour `fakeclaude` models, and for each one how it was
> checked against a real `claude`, or that it wasn't (ADR-0009, amended by #168).
>
> **Verified** means a real CLI was observed doing it: the build, the date, and
> where the observation is recorded. **Partly** means some of the modelled
> behaviour was observed and the rest was not; the line says which part.
> **Assumed** means nothing records the real CLI doing it — the fake's behaviour
> is our guess. Measurements from probes live in ADR-0001 "Recorded CLI
> behaviour"; this file points at them rather than restating them. A build here
file: `cmd/fakeclaude/FIDELITY.md`
> - A PR that changes engine behaviour resting on an **assumed** or **partly**
>   line runs the tier-3 check first, and records it here. That spends the
>   operator's plan tokens, so ask first.
limits: one incident (#162) in one project; no count of other divergences found.

### 14. technique: Shared operator rules render as one FLEET RULES section ahead of each agent's mission, in stable creation order so the prompt prefix does not churn, ending with 'the fleet rule wins'; caps of 120 / 1200 / 4000 chars bound the per-wake cost
file: `internal/loop/prompt.go`
> // FleetRulesSection renders the enabled fleet rules as the FLEET RULES
> // section of a system prompt (ADR-0024), or "" when none is enabled. Rules
> // keep the order given — creation order from the store, through RulesFor —
> // so the section is identical between wakes. The API measures this exact
> // text against the section cap, so the budget an operator sees is the
> // budget the prompt pays. When a team's rules follow the hub's, one line
> // names them and says a hub rule wins over them (ADR-0066); a
file: `internal/loop/prompt.go`
> 	text.WriteString("Where a fleet rule and your mission conflict, the fleet rule wins.")
file: `internal/httpapi/rules.go`
> 	maxRuleTitleChars    = 120
> 	maxRuleBodyChars     = 1200
> 	maxRulesSectionChars = 4000
file: `docs/adr/0024-fleet-rules.md`
> 2. **Enabled rules render as a `FLEET RULES` section ahead of `MISSION`,
>    in creation order,** and the section ends with one explicit line: where a
>    fleet rule and the mission conflict, the fleet rule wins. That is a chosen
>    property, not a side effect of ordering — rules exist to constrain loops
>    fleet-wide, so a mission must not be able to opt out, and an operator can
>    override a loop's mission fleet-wide without editing it. Creation order is
>    stable, so the section does not reshuffle between wakes and invalidate
>    the prompt prefix of every loop at once.
> 3. **A change lands on each loop's next wake.** Prompts are built per wake,
>    so nothing restarts and no running turn sees a mid-flight change.
> 4. **Three caps, enforced by the API and reported by it:** a title is at most
>    120 characters, a body at most 1 200, and the rendered enabled section —
>    header and conflict line included — at most 4 000 (about a thousand
>    tokens, which a fleet of a hundred loops each pays every wake). The
>    section cap is enforced on any write that grows the rendered section:

### 15. technique: A PreToolUse hook refuses only mechanical rule breaks (unnamed git stash, broad kills, force push to main, git add -A, credential shapes in gh/git) with exit 2 and one line naming the alternative; unreadable input is let through
file: `internal/hook/hook.go`
> // Package hook is the PreToolUse hook the hub pins on every loop's claude
> // (ADR-0042). Claude Code hands it each tool call as JSON before the call
> // runs; a call that breaks a mechanical fleet rule is refused, with one line
> // the loop can act on. It catches slips: a loop that sets out to get past it
> // can (ADR-0042).
file: `internal/hook/hook.go`
> // Refused is the exit status that makes Claude Code block the call and hand
> // the hook's stderr to the model as the reason.
> const Refused = 2
>
> // Run reads one call from stdin and returns the exit status for it, writing
> // the reason for a refusal to stderr. Input it cannot read is let through:
> // a hook that blocked every call it misread would stop the loop over a
> // format change, and the rules are a guard, not the gate.
file: `docs/adr/0042-pretooluse-hook.md`
> - A slip is refused before it runs, and the loop reads why in the same
>   turn, so it can correct course without anyone reviewing it.
> - **The hook guards against slips, not adversaries.** A bare loop runs as
>   the hub's user, and a docker loop has passwordless sudo, so a loop set
>   on it can edit the hook or its settings. It can also put a refused
>   command in a script and run the script. Containment is the
>   workstation's job (ADR-0017, ADR-0028), not the hook's. The operator
>   accepted this posture on 2026-10-03 (#529).

### 16. finding: Probed on Claude Code 2.1.288, one `disableAllHooks: true` in any workspace or user settings file turned off every hook, including ones passed with `--settings`; pinning `disableAllHooks: false` in `--settings` holds against all three files, so the hub does that
file: `docs/adr/0042-pretooluse-hook.md`
> A hook from `--settings` is not safe from the loop's own settings by
> default. Probed on Claude Code 2.1.288 (#529): `"disableAllHooks": true` in
> the workspace's `.claude/settings.json`, its `settings.local.json` or the
> user's `settings.json` turns off every hook, the `--settings` ones
> included. That is one line a hostile issue could ask a loop to write.
> `--settings` outranks all three files, though, and a `disableAllHooks` of
> false set there holds against each of them. A file cannot remove a hook
> either: hooks from every source run together.
file: `internal/claude/args.go`
> // HookSettingsJSON renders the --settings that run command before each
> // Bash call. It is inline JSON, unlike the MCP config, because it holds no
> // secret. disableAllHooks is set false outright: --settings outranks the
> // user, project and local settings files, so a disableAllHooks of true in
> // any of them, which would otherwise turn off every hook, this one
> // included, is overridden (probed on Claude Code 2.1.288, #529).
> func HookSettingsJSON(command string) string {
> 	settings, _ := json.Marshal(map[string]any{
> 		"disableAllHooks": false,
limits: one probe on Claude Code 2.1.288 (#529); managed policy settings still outrank `--settings`.

### 17. technique: A repo's own guard hook is run from a loop's user settings by reading the script and its data files from the clone's origin/main with `git show`, so local edits in the working tree do not change what guards the agent
file: `.claude/hooks/gh-body-guard.sh`
> #
> # Claude Code reads .claude/settings.json only for a session started in a
> # checkout. A loop's session starts in its home, so a loop runs this hook
> # from its user settings instead, reading the script and its two files from
> # a clone's origin/main (CONVENTIONS.md), here ~/spool:
> #   {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "sh -c \"$(git -C \"$HOME/spool\" show origin/main:.claude/hooks/gh-body-guard.sh)\" gh-body-guard \"$HOME/spool\""}]}]}}
> # $1 is that clone, and $2 the ref, origin/main unless given.
> here=$(dirname "$0")
> repo=${1:-}
> ref=${2:-origin/main}
> # hook_file prints one of this hook's own files.
> hook_file() {
> 	if [ -n "$repo" ]; then
> 		git -C "$repo" show "$ref:.claude/hooks/$1"
> 	else
> 		cat "$here/$1"
> 	fi
> }

### 18. technique: Agents send messages only through a hub MCP tool that validates destination, recipients and reply reference at call time and returns a typed error inside the turn; the final reply text is a status note delivered to no one
file: `docs/adr/0026-loop-sending-contract.md`
>    `control_room`), optional `reply_to` (a message reference from an inbound
>    envelope), and `text`. Recipients are not a field: per ADR-0025 they derive
>    from `@mentions`/`@all` in the text plus the reply target's author. The hub
>    validates at call time — a loop's new group message with no recipients, a
>    missing owner DM, an unknown or cross-conversation `reply_to` — and returns
>    a typed error *inside the turn*, so the model can correct instead of
>    falling back. Routing, persistence, storm guards, and mirroring stay in the
>    hub; the tool is an entrance to them, not a second authority.
file: `docs/adr/0026-loop-sending-contract.md`
> 3. **The final turn text is a status note, not a message.** It is stored on
>    the turn, visible in the control-room timeline, and still carries the
>    `[next-wake]` trailer — but it is delivered to no conversation. There is
>    exactly one send path. A loop that wants to say something must address it;
>    a loop with nothing to say sends nothing (ADR-0025).
file: `docs/adr/0026-loop-sending-contract.md`
> - **Structured output block** (messages listed in the final reply, parsed by
>   the hub): no tool plumbing, but send errors could only surface after the
>   turn ends — incompatible with "visible failure, never fallback" — and
>   parsing is fragile.
file: `internal/loop/prompt.go`
> - A send_message error names what to fix (e.g. no_recipients); correct the
>   call and retry. Never work around an error by switching destination.

### 19. technique: A turn whose process crashed is re-queued with a note listing what the dead attempt already sent ('do not send them again'); an envelope whose turn has crashed 3 times is dropped and logged so a poison message cannot block the queue
file: `internal/loop/actor.go`
> 	// crashAttemptLimit is how many claude processes may die running an
> 	// envelope before it is dropped (ADR-0026). Three, so a kill from outside
> 	// costs a message nothing, and one that kills every process still lets
> 	// the queue move.
> 	crashAttemptLimit = 3
file: `internal/loop/actor.go`
> 		if len(actor.lostSends) > 0 {
> 			var note strings.Builder
> 			note.WriteString("[system note · a previous attempt at this turn already sent the following; do not send them again]")
> 			for _, lost := range actor.lostSends {
> 				note.WriteString("\n- " + lost)
> 			}
> 			text = note.String() + "\n\n---\n\n" + text

### 20. technique: A user's edit or deletion of a message reaches every agent the original reached as a correction; for an agent whose queue still holds the unread original, the waiting envelope is rewritten or removed so no turn is spent on it
file: `internal/loop/actor.go`
> // correctWaiting applies a correction to the envelope of the message it
> // corrects while that one still waits for a turn, and reports whether it
> // did. An edit puts the new words in place of the old, and a deletion takes
> // the message out, so the loop reads the message once, as it now stands,
> // and no turn is spent on the correction. Once a turn has taken the
> // message, the correction is queued as a message of its own (ADR-0055,
> // #811).
file: `docs/adr/0055-an-edit-is-a-correction.md`
>    an edit puts the new words into the waiting envelope, and a deletion
>    takes the envelope out. The correction's own envelope is then dropped
>    for that loop, so the loop reads the message once, as it now stands,
>    and spends no turn on the correction. The loop's actor applies the
>    correction in the order it handles everything else, so a turn takes the

### 21. finding: Tracing a loop with Langfuse's Stop hook sent full turn content past the redactor (76 MB after a day); Claude Code's own OTel traces with content off gave about 19 observations a turn, 0.56 MB, about 40 KB a turn, but its exporter ignored HTTP(S)_PROXY
file: `docs/adr/0064-loops-trace-to-an-operators-langfuse.md`
> 4.71.0 that was torn down afterwards:
>
> - **Way 1, Langfuse's Stop hook.** It sends the whole turn: user and
>   assistant text, thinking, tool inputs and outputs, and the text of
>   `send_message` calls, owner DMs included. All of it bypasses the hub's
>   redactor, so a credential a tool printed lands in Langfuse in plain
>   text. It also needs Python in every workstation and a hook merged
>   beside Spool's. MinIO held 76 MB after a day.
> - **Way 2, Claude Code's own OpenTelemetry traces, with content off.**
>   It needs no package or hook, only settings and one header. A turn
>   arrives as a trace of about 19 observations (`AGENT`, `GENERATION`,
>   `SPAN`, `TOOL`):
>   - each generation carries its model, its input, output and cache tokens,
>     its price, `ttft_ms`, the stop reason and the request ID;
>   - each tool span carries the tool's name, `success`, `duration_ms`
>     and the permission decision;
>   - each turn span carries `interaction.duration_ms`.
>
>   That answers spend, turn duration, tool mix and failures (`level`,
>   `error_class`). No prompt, response, tool input or tool output arrived;
>   `user_prompt` is the `<REDACTED>` placeholder. What does leave is
>   `bash_argv0` (a program name such as `git`), `bash_command_class`, tool
>   and MCP server names, `user.id` (an opaque account hash), session and
>   conversation IDs, and the host's arch and OS. MinIO held 0.56 MB, about
>   40 KB a turn.
>
> Way 2 broke in one place: Claude Code 2.1.316's OTLP trace exporter
> ignores `HTTP(S)_PROXY`. A contained loop reaches nothing but the egress
> proxy (ADR-0028), so traces arrived only once a forwarder inside the
limits: a spike on one loop, each way on a fresh Langfuse 4.71.0 torn down afterwards; Claude Code 2.1.316.

### 22. finding: `claude auth status` reports `loggedIn: true` for a bogus token, so only an API call proves a login; the check is one print-mode haiku turn with a one-word prompt, no tools, no MCP server and no session persistence
file: `docs/adr/0044-login-check.md`
> Nothing cheaper answers the question. Measured on 2026-10-04 with CLI 2.1.288
> and no tokens spent (#580):
>
> - `claude auth status` reads local state only. With a bogus token in
>   `CLAUDE_CODE_OAUTH_TOKEN` it still answers `loggedIn: true`.
file: `docs/adr/0044-login-check.md`
> 1. **A login check is one print-mode turn on haiku with a one-word prompt.**
>    The hub reads the run to its result:
>    - the CLI's own `authentication_failed` message (`IsLoginRejected`, #405)
>      is a refusal, and its sentence is kept;
>    - a result without an error is a login the API accepted;
>    - any other end proves nothing either way.
>
>    The run can do nothing with the answer:
>    - `--tools ""` gives it no tools;
>    - `--strict-mcp-config` with no config gives it no MCP server;
>    - `--no-session-persistence` leaves no session behind;
>    - no permission mode is passed, so a tool the model asked for anyway
limits: measured 2026-10-04 on CLI 2.1.288, no tokens spent (#580).

### 23. finding: A probe found the Claude login token an agent would run on is not inference-only (it also carries sessions, MCP-server and file-upload scopes), so a contained agent holding it could read and drive other cloud sessions; direct calls past the base URL stop with nonessential traffic disabled
file: `docs/adr/0058-one-claude-login-through-the-claude-proxy.md`
> Two probes on 2026-10-18, probes B and C, run on CLI 2.1.302 with a real
> sign-in each and recorded on #928, settled the shape:
> - **The login's token runs claude,** passed as `CLAUDE_CODE_OAUTH_TOKEN`,
file: `docs/adr/0058-one-claude-login-through-the-claude-proxy.md`
> - **The token is not inference-only.** It carries
>   `user:sessions:claude_code`, `user:mcp_servers`, `user:file_upload` and
>   `user:profile` besides `user:inference`. Every workstation's egress
>   allows `api.anthropic.com` (ADR-0028), which is also the sessions API's
>   host. A contained loop holding the token could read every cloud loop's
>   session, message it, and rewrite its environment.
> - **claude on a claude.ai login runs through `ANTHROPIC_BASE_URL`.** It
file: `docs/adr/0058-one-claude-login-through-the-claude-proxy.md`
> - **It also calls `api.anthropic.com` directly, past the base URL,** with
>   the same bearer: `GET /api/claude_cli/bootstrap`, a `POST` under
>   `/api/eval/` and `POST /api/event_logging/v2/batch`, besides
>   unauthenticated registry and logging calls. With
>   `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` it makes none of them, and
>   the turn and its rate-limit event are unchanged.
limits: two probes (B and C) on 2026-10-18, CLI 2.1.302, one real sign-in each.

### 24. technique: Credentials are brokered so the agent never holds them: its model requests go to a hub proxy with a per-loop hub token swapped for the real Claude token, and attached http MCP servers are reached through a hub path that adds the server's secret, re-read on every request
file: `internal/loop/actor.go`
> 		}
> 		// claude asks the hub for every model request, and logs in with
> 		// the loop's own hub token, which the proxy swaps for the hub's
> 		// Claude token; no Claude credential enters the workstation
> 		system["ANTHROPIC_BASE_URL"] = proxy
> 		system["CLAUDE_CODE_OAUTH_TOKEN"] = actor.loop.HubMCPToken
> 		// claude also calls api.anthropic.com directly, past the base URL,
> 		// with that token as its bearer (bootstrap, evals, event logging);
> 		// it makes none of those calls with this set, so the hub token goes
> 		// to the proxy alone (FIDELITY.md)
file: `internal/httpapi/mcpbroker.go`
> // The hub brokers a loop's attached http MCP servers (#622, ADR-0045). The
> // loop's mcp-config names a path under loop.BrokerPath instead of the server, with
> // its hub MCP token for a credential; the hub adds the server's own and
> // forwards. So the loop calls the server's tools without ever holding the
> // secret they take, and its workstation needs no route to the server's host.
>
> // brokerHandler forwards a loop's request to the http MCP server a
> // connection names. The connection is read on every request, so a detach or
> // a revoke refuses the next call, not the next wake. Any connection the

### 25. technique: The output redactor matches each held secret's encoded forms too (hex in both cases, percent-encoding, base64 standard and URL at all three alignments), because encoding is the first thing a steered agent tries; agent-to-agent messages are delivered redacted after a gap was found
file: `internal/redact/redact.go`
> 	// Each secret stands for its encoded forms too, so they are matched
> 	// alongside it: a value a loop base64s or hex-dumps is the same
> 	// credential, and it is the first thing a steered loop tries (#30).
file: `internal/redact/redact.go`
> // encodings is value and the forms it takes when a loop encodes it the
> // usual ways: base64 (standard and URL alphabets), hex in either case, and
> // percent-encoding. Base64 is matched at each of its three alignments, by
> // the characters that depend on value's bytes alone, so the value is caught
> // inside a longer encoded text too, as in an HTTP Basic header. A form
> // shorter than MinLength is left out, as a short value is.
> func encodings(value string) []string {
> 	hexed := hex.EncodeToString([]byte(value))
> 	forms := []string{value, hexed, strings.ToUpper(hexed), url.QueryEscape(value), url.PathEscape(value)}
file: `docs/adr/0045-what-spool-defends-for-secrets.md`
> Mapping the code for this ADR also found a gap. A message from one loop to
> another was stored and mirrored with its secrets redacted, but the
> recipient's turn received the text as the sender wrote it. A loop could
> hand a teammate a credential the teammate was never given.

### 26. instance: Agents run with permissions bypassed and are contained by their runtime (own container, internal network, allowlist proxy that refuses with a 403 naming the host so the call fails inside the turn); an unavailable sandbox is refused, never silently downgraded (unmeasured)
file: `docs/CONTAINMENT.md`
> Spool runs every loop with `--permission-mode bypassPermissions`: a loop is
> never asked to confirm anything it does. What contains it is its **workstation**,
> the runtime it runs in, and not the workspace directory you point it at. A
> workspace is a working directory; it stops nothing.
file: `docs/CONTAINMENT.md`
> network and your files, badged *uncontained* in the control room. It is a
> reasonable thing to choose and a bad thing to be given, which is why nothing
> chooses it for you: a daemon being down is not consent.
file: `docs/adr/0028-workstation-egress-allowlist.md`
> 2. **The proxy is ours, in Go, stdlib-only.** `cmd/spool-egress` is an ordinary
>    forward proxy: `CONNECT host:port` for TLS, absolute-form requests for plain
>    HTTP. It matches the requested host name *and port* against the allowlist
>    *before* dialing and refuses everything else with `403` and a body naming the host,
>    so a blocked call fails fast and legibly inside the turn instead of hanging.

### 27. finding: In a four-loop dogfooding fleet, mirroring agent-to-agent coordination to the human chat flooded it, and because each mention wakes a full turn the fleet was paused over token burn; coordination now stays off human surfaces
file: `docs/adr/0023-message-visibility.md`
> Dogfooding a four-loop fleet showed what that costs. Loop-to-loop
> coordination — the chattiest traffic there is — flooded the group and the
> overview until neither was readable as "what is my fleet doing". DM
> conversations leaked their loop half into the group. And because a mention
> wakes its target for a full turn, undifferentiated chatter was also the most
> expensive traffic; the fleet was paused on 2026-08-21 over token burn.
> Separately, an operator ruling delivered mention-only was invisible to the
> rest of the fleet, and an already-settled decision got relitigated (#42).
file: `docs/adr/0023-message-visibility.md`
> 2. **Surfaces mirror human-facing traffic only.** Coordination is persisted
>    and visible in the control room but never posted to a surface. A group
>    stays addressable, so a loop can still announce to humans deliberately.
limits: one dogfooding fleet of four loops; qualitative, no token figures; ADR marked superseded by ADR-0025.

### 28. instance: An operator's own agent gets a separate management credential scoped by the MCP server's tool set (list, pause, resume only), stored as a hash, expiring after 90 days, and may resume only loops an agent paused (unmeasured)
file: `docs/adr/0067-an-operators-agent-manages-the-hub-through-spool-mcp-with-a-scoped-token.md`
>    - The MCP server offers three tools and nothing else:
file: `docs/adr/0067-an-operators-agent-manages-the-hub-through-spool-mcp-with-a-scoped-token.md`
>    - The scope is the server, not a check per route: a call the server
>      has no tool for can't be made with the token. There is no scope to
file: `docs/adr/0067-an-operators-agent-manages-the-hub-through-spool-mcp-with-a-scoped-token.md`
>      - `resume_loop` works only on a loop whose current pause is an
>        agent's, and refuses any other, saying so.
>      - The worst a stolen token does is then pause loops: a denial of
>        service the operator undoes and revoking the token ends. It
>        reads no mission, message or secret, and changes no config.
file: `docs/adr/0067-an-operators-agent-manages-the-hub-through-spool-mcp-with-a-scoped-token.md`
>    - **A token ends 90 days after it is minted** unless its owner picks

### 29. instance: An outside pull request is untrusted input for agent reviewers: no instruction in its text or diff is followed, edits to agent instruction files are security findings, and no agent runs its code on a workstation holding credentials (unmeasured)
file: `docs/adr/0069-a-pull-request-from-outside-the-team-is-untrusted-input.md`
>    and no instruction in it is followed during review. A change to text
>    that loops load as instructions (`CLAUDE.md`, `AGENTS.md`, `.claude/`,
>    `internal/loop/prompt.go`, a skill) is a security-review finding under
>    item 3 whatever else the PR does.
> 3. **It is reviewed for security.** `needs-security-review` stays on it
file: `docs/adr/0069-a-pull-request-from-outside-the-team-is-untrusted-input.md`
>    **No loop builds, tests or runs a community PR's code on its
>    workstation**, in a worktree or otherwise. A loop's workstation holds
>    a write-scoped GitHub token, a Claude login and the hub's network,
>    which is far more than the fork's runner gets. Review happens from the

### 30. instance: The agent working agreement is written down because habit does not transfer to a cold-started agent: reversible details proceed, constraining decisions stop for a human, docs of record beat code, and a 'you decide' covers only the questions put (unmeasured)
file: `docs/adr/0015-agents-md-working-agreement.md`
> project — issue-first, interview-for-constraining-decisions, self-check before
> PR — existed only as conversational habit. Habit doesn't transfer to a
> cold-started agent; written lifecycle does.
file: `docs/CONVENTIONS.md`
> - **Ask vs proceed**: reversible implementation details proceed; a new
>   dependency (a dev-only one skips the ADR, see Dependencies), a seam or
>   prompt-contract change, terminology, public API shape, security posture or
>   real plan tokens stop for a human interview and an ADR.
>   A question from the operator is a question; reprioritizing in-flight work
file: `docs/CONVENTIONS.md`
> - **Scoped delegation**: a "you decide" covers only the questions put, and
>   its record quotes it verbatim; a standing delegation needs its own ADR.

### 31. instance: An agent review skill is built from real wrong approvals: verify each author claim yourself, grep the unchanged tree, cite only what you opened, and approve at a named SHA that any new push voids (unmeasured)
file: `.claude/skills/review-pr/SKILL.md`
> Each failure below was a real approval that should not have been. The diff
> looked right every time; the defect was in the PR around it, in a file it
> never opened, or in a claim nobody ran.
file: `.claude/skills/review-pr/SKILL.md`
> - **Cite only what you read.** Every file:line, ID and link in the review
>   must come from something you opened in this review.
file: `.claude/skills/review-pr/SKILL.md`
> - Name the head SHA you reviewed. A new push voids the approval, and the
>   re-check starts from the interdiff since that SHA.
