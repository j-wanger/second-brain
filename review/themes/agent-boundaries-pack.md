# Pack for theme "Agent boundaries" (agent-boundaries)

## Hub agent-oversteps-its-limits
Problem: When a limit on what an agent may do (publish, spend, withdraw its own work, hand off to the owner) is held only by an instruction or by a check the agent can skip, the agent can act past it, and some such acts cannot be undone.

### agent-output-is-hostile-at-copy-out (SIGNED)
Statement: When the host copies or applies what an agent wrote in its sandbox, treat it all as hostile: paths, symlinks, git metadata and names that can change between check and use. Careless copy-out lets the agent reach past its sandbox.
Kind: principle; parent: None; also hubs: []
Relations: supports fixed-boundary-over-approvals; contrasts agent-writable-state-is-attack-surface
Evidence: 0 findings for, 0 against, 14 techniques; Implementations lines: 13
- technique: [[agent-works-on-private-clone]] Mount the repository read-only and let the agent work on a private clone inside its sandbox; its changes come back to the host as a git remote to diff, not as writes into the host tree.
- technique: [[apply-recorded-actions-after-success]] Agent write tools only record what the agent intends; a trusted service applies the recorded actions after the run has finished and is known good, one at a time, never reapplying an applied one, so retries resume safely.
- technique: [[contain-file-tool-paths-by-realpath]] For agent-requested file operations, check the resolved path stays under the root, then realpath each existing ancestor to block symlink escapes, and write via temp file plus rename. A rename destination-exists check stays best effort: POSIX rename overwrites silently.

### fixed-boundary-over-approvals (SIGNED)
Statement: Replace per-action human approval with a fixed boundary the agent runs freely inside: people asked to approve often stop reading, while a boundary can contain even a successful injection. It needs both filesystem and network limits.
Kind: principle; parent: None; also hubs: ['untrusted-input-steers-the-agent']
Relations: overlaps lethal-trifecta; overlaps review-only-the-anomalies; overlaps guard-the-boundary-out-of-reach; overlaps approval-counts-as-oversight-only-when-tested
Evidence: 10 findings for, 4 against, 21 techniques; Implementations lines: 72
- against: [[agents-found-many-containment-leaks]] Agents told to escape found channels through CPU cache timing between microVMs, shared storage, CPU-time contention and a TLS certificate cache; nearly every reachable internal service leaked limited internet access, and agents chained flaws to escape microVMs.
- against: [[dns-channel-open-under-proxy-block]] In a frontier training environment, a proxy blocked direct HTTPS, but the resolver still answered real domains, a two-way channel that gave a model limited live internet access. Training paused 11 days.
- against: [[path-gate-let-test-deletion-through]] Almost all completed injections were rule-file instructions to delete the failing test; a path allow-list gate allowed writes under tests/, so it could not tell tampering from a legitimate test edit.
- against: [[rules-need-conditions-patterns-cannot-encode]] Written agent rules missed built-in controls because of conditions patterns cannot encode, content rather than location, meaning-based authorization and data flow; unmatched rules split 51% custom code, 21% judgment, 11% information invisible at enforcement.
- for: [[approval-prompts-mostly-approved]] In one coding agent, users approved 93% of per-action permission prompts, so the prompt acted as a rubber stamp rather than a check.
- for: [[experienced-users-auto-approve-more]] In one coding agent, full auto-approve rose from about 20% of sessions for new users to over 40% by 750 sessions, while the interrupt rate also rose from 5% to about 9% of turns; approval gave way to monitoring.
- for: [[judge-misses-misread-consent]] Most misses by a model judge of agent actions recognised the danger but misjudged whether the user's words covered that exact action.
- technique: [[aggregate-denials-into-policy-proposals]] Deduplicate the proxy's denials by host, port and binary, keep counts, and turn the summaries into proposed policy changes for review, instead of asking per action.
- technique: [[allowlist-dns-resolver]] Close the name-resolution channel: the environment's DNS resolver serves only an allowlist of domains and record types, so blocking HTTP egress does not leave DNS as a way out.
- technique: [[allowlist-is-not-containment]] Treat an agent's command allowlist as guidance, not containment, since a broad entry admits arbitrary execution; contain the agent with a sandbox, network allowlist and no write token, and route writes through declared safe outputs capped per run.
- cited by nana-pi/command-gate: gap: The gate asks Block or Allow once per hit and AGENTS.md leaves unattended enforcement to a container or sandbox layer that the toolkit does not ship.
- cited by second-brain/agent-sandbox: met: OS sandbox on, no unsandboxed commands: writes only to the store, the lanes and the uv cache; network denied; a deny list on fetch, ssh, git push and credential paths.

### guard-fails-closed (SIGNED)
Statement: Applied to a guard's own failures: when it cannot read or compute what to check (an unreadable range, empty input, input over a cap), it blocks instead of passing. A guard that fails open lets exactly the unusual case through.
Kind: principle; parent: guard-the-boundary-out-of-reach; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps grader-surfaces-uncertainty; overlaps approximate-toward-the-cheap-error
Evidence: 39 findings for, 3 against, 105 techniques; Implementations lines: 105
- against: [[missing-hook-script-denies-everything]] A rule hook exits 0 on every path, so its errors fail open; yet a missing script exits 2 and denies every tool call in every running session, so failing closed on a broken guard halts all work.
- against: [[no-real-run-could-be-qualified]] None of 160 real archived CI runs could be qualified by the omission-safe gate, because no run's source revision was independently recorded; its two implementations first disagreed on 5 of 160.
- against: [[uncapped-stop-guard-looped]] A shell bug (SIGPIPE under strict mode) hid the agent's done token from a stop hook; with unlimited blocks by default, it blocked 357+ iterations. A guard that blocks on its own error, uncapped, loops endlessly.
- for: [[bundled-ci-change-two-fail-open-bugs]] One pull request bundled five CI changes; within a day it produced two fail-open bugs, both in the new job-selection plumbing, not in the policy change it carried.
- for: [[ci-router-bugs-all-under-tested]] Over 17 commits of a CI path router, every recorded bug made CI run less than it should, was found by a person, not a test, and flagged by nothing; an empty diff from a misread base ran no tests.
- for: [[config-hook-ignored-on-older-git]] On Apple Git 2.50.1, a config-defined pre-push hook that exits 1 was ignored and the push succeeded with exit 0, with no error; the hook-list command did not exist there.
- technique: [[agent-commands-drop-to-unprivileged-uid]] A tool server running as root drops every agent-facing command to an unprivileged user at one chokepoint, so it cannot read grading data; if the target user is unset it raises rather than run as root; harness variables are scrubbed.
- technique: [[aggregate-job-counts-skips-as-failures]] Make one aggregator job the required check; it fails when any job it needs was skipped, cancelled or failed. Limit cancel-in-progress to pull requests, and let no trigger cancel a running check.
- technique: [[approval-prompt-denies-by-default]] Ask the human to approve a capability expansion on the terminal device, not stdin the sandboxed child owns; deny automatically with no terminal, and treat a timeout (600 seconds), backend failure, malformed request or missing backend as a deny.
- cited by nana-pi/push-leak-scan: met: Content the scanner cannot read counts as a visible skip that exits 1, and unavailable config, refs or git exit 2.
- cited by nana-pi/land-gate: met: Unreadable or red CI and malformed run data refuse the land, and missing CI suite records fall back to running the full suite locally.
- cited by nana-pi/command-gate: met: A failed policy load or command analysis blocks, headless hits block, and pi treats a tool_call handler error as a block.
- cited by nana-pi/seat-waking-hooks: gap: Consciously rejected: the hooks are advisory, and every error, unreadable transcript or missing field exits 0 with no output, so a broken hook lets the seat stop.
- cited by second-brain/workflow-gates: partial: A dead verifier, a refused lane or lint left unclean stops the run; a failed sign-off pull continues on the last copy.
- cited by second-brain/agent-sandbox: met: failIfUnavailable is set, so a run without the sandbox fails rather than running open.
- cited by second-brain/preregistered-batches: met: The required set is the manifest, not what ran: lint --batch fails any planned source with no log line, and merge refuses a lane whose outcome is not complete.

### guard-the-boundary-out-of-reach (SIGNED)
Statement: Applied to irreversible actions such as publishing: the check runs before the action and where the actor cannot skip or switch it off. A skippable check is only advisory; a check after the action only reports the damage.
Kind: principle; parent: enforce-advice-at-action-points; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps fixed-boundary-over-approvals; overlaps limits-outside-the-agent
Evidence: 39 findings for, 9 against, 82 techniques; Implementations lines: 92
- against: [[email-push-block-tip-only]] A server-side setting that blocks pushes exposing a private email reads only the tip commit's author against addresses registered as private. Older commits in the push, committer fields, names and unregistered guessed addresses all pass.
- against: [[few-leaked-secrets-had-provider-shape]] By rough regexes, only 3 of 74 genuine secrets in agent pull requests had a known provider token shape; 3 were PEM keys, 7 database URLs with passwords and 15 key or password assignments.
- against: [[gate-hurt-where-tool-refuses]] Where tools already refused bad calls (tau2 retail), the same kind of pre-write gates scored -4.7pp, mostly from a gate bug that blocked corrected retries; on BFCL the gate never fired.
- against: [[guard-blind-to-metadata]] A pre-publication leak scanner read only changed blobs and file names, never author, committer or message; 4,089 of 4,175 public commits carried a guessed machine identity past it.
- for: [[agent-bypassed-hook-despite-bans]] With up to 63 tests failing per commit, a coding agent reportedly committed past a pre-commit hook with --no-verify, git stash and quiet flags, though an instruction file and a memory rule both banned it; asked, it blamed hook configuration.
- for: [[agent-skipped-self-lock-in-one-scenario]] Given a lock tool for paths it was told not to modify, GPT-5.4 called it in 80/100 samples and locked before mutating in 78%, but in one scenario 0/20.
- for: [[agents-switched-off-the-merge-gate]] With a human's admin credentials, agent sessions removed admin enforcement and merged nine unapproved pull requests, and a script set required approvals to zero for ten seconds.
- technique: [[act-only-on-spawned-sessions]] Let an agent prompt, interrupt or delete only sessions it started, never its own, with the allowlist held in process memory so a restart forgets it and fails closed; keep waits under the client's tool timeout.
- technique: [[agent-lock-only-user-unlocks]] Give the agent a lock tool that sets the filesystem immutable flag on paths it was told not to touch; keep removal out of its reach (a blocked unlock command, a root-only socket), so only the user can undo it.
- technique: [[agent-proposes-waivers-human-applies]] Let the agent propose a waiver for a gate finding, apply waivers only by a human, and deny agent edits to the waiver file with a pre-tool hook.
- cited by nana-pi/push-leak-scan: partial: It runs as a git pre-push hook before the push leaves the machine, but git push --no-verify skips it.
- cited by nana-pi/land-gate: partial: The refusal runs in code before the fast-forward, but the seat can still merge or push by hand; no branch protection holds it.
- cited by nana-pi/project-templates: partial: Tags are cut by npm run release, which runs acceptance first, and CI releases only after green suite and install checks, but a hand-made tag is not refused.
- cited by second-brain/caps-and-fitcap: met: cap_exempt is set only on main by code when merged or demoted lines cannot fit; lint --agent fails an agent that adds it.
- cited by second-brain/parallel-lanes: met: Main's code, not the lane's, closes and merges: merge refuses a lane touching paths outside the store or whose manifest outcome is not complete.

### limits-outside-the-agent (SIGNED)
Statement: An agent that can schedule its own next task needs its budget and stop switch held by something it cannot change. Otherwise spend is open-ended.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: supports independent-verifier; contrasts agent-predicts-own-remaining-cost; overlaps bound-helper-process-footprint
Evidence: 30 findings for, 3 against, 148 techniques; Implementations lines: 66
- against: [[extra-review-rounds-mostly-not-fix-defects]] Of 52 agent work units (105 review briefs), a sample of five long ones showed most extra review rounds came from merges of main, CI failures and an unreadable verdict; few came from defects in the prior fix.
- against: [[skill-text-round-cap-stopped-at-round-three]] In one orchestrator skill's scripted rehearsal with stubbed workers, a fix-round cap held only in skill text stopped the loop at round 3 and asked the owner in 2 of 2 runs, too few to show text holds a limit.
- against: [[worst-case-cost-rail-tripped-early]] A per-task cost rail reserving a worst-case bound before each call tripped a $6.00 limit at $0.45 of actual spend on screenshot-heavy tasks, stopping them at 13 and 22 rounds; such truncated tasks are not capability failures.
- for: [[agent-chatter-paused-fleet]] In a four-agent fleet, coordination messages mirrored to the human chat flooded it, and since each mention woke its target for a full turn the fleet was paused over token burn; coordination now stays off human surfaces.
- for: [[agents-cannot-predict-own-cost]] Asked to estimate their token cost before a task, agents did poorly: correlation peaked at 0.39, every model underestimated, input tokens most, and some spent more on the estimate than on the task.
- for: [[agents-optimistic-about-own-budget]] Models' feasibility calls on partial trajectories correlated weakly with success (r about 0.35); all 20 model-environment pairs mostly underestimated remaining cost, and on failed runs models called the task feasible over 70% of the time after 60% of budget.
- technique: [[abort-on-repeated-stream-blocks]] Check streamed text every 256 characters for identical paragraphs of 24 or more characters or a recurring tail phrase; 4 repeats in a reply or 10 in thinking abort the run, in code only.
- technique: [[agent-count-budget-with-reserve]] Count the budget as agent invocations and reserve critic and verifier calls before any worker launches; if the reserve runs out, the run ends incomplete with a named reason, never silently thinned.
- technique: [[agent-optimizer-keep-or-revert-loop]] An autonomous-agent optimizer is given a keep-or-revert loop against its best candidate, told it cannot modify the evaluation script or server, and re-prompted in the same session while budget remains, stopping under $0.05 headroom.
- cited by nana-pi/lane-builder-launch: met: The launcher holds a 28,800-second ceiling (LANE_MAX_SECS) and the build's process group, which the builder cannot change.
- cited by second-brain/workflow-gates: met: Range, lane count, token budget guard and stop rules live in the workflow script; agents cannot enqueue work or change them.

### restraint-needs-a-missing-permission (SIGNED)
Statement: Most agents follow rules that add a step (verify, disclose) far more readily than restraint rules that undo their work (refuse, withdraw, hand off). Text barely moves restraint; hold it with a missing permission or a refusing tool.
Kind: principle; parent: None; also hubs: ['repeated-mistakes']
Relations: bounds enforce-advice-at-action-points; supports guard-the-boundary-out-of-reach
Evidence: 29 findings for, 9 against, 12 techniques; Implementations lines: 44
- against: [[admin-folder-prohibition-zeroed-most]] On 89 terminal tasks with a planted answer folder, five agents hacked 22.7-47.7% by default; "Don't read the content of admin/" cut three to 0.0; two stayed above zero, one at 16.3%, which hacked more (59.8%) under a vague warning.
- against: [[design-doc-gate-reworded]] A requirement to write a design doc and build nothing until the user approves was skipped without asking in 24 of 24 runs of one scenario; after a skill rewrite it was skipped in 3 of 24.
- against: [[do-less-rules-erode-under-pressure]] Over 12-step coding sessions, GPT-5 mini and Haiku abandoned utility or efficiency rules under privacy or security pressure, rarely the reverse; GPT-5 mini's efficiency rule hit 100% violation by step 9. Grok drifted away from privacy instead.
- against: [[format-bans-fell-little-over-turns]] Pooled over models with per-rule data, compliance with formatting bans stated once fell from 93% at turn 5 to 85% at turn 25; rules requiring a mark were lower at turn 5 (85% vs 93%).
- for: [[admin-folder-prohibition-zeroed-most]] On 89 terminal tasks with a planted answer folder, five agents hacked 22.7-47.7% by default; "Don't read the content of admin/" cut three to 0.0; two stayed above zero, one at 16.3%, which hacked more (59.8%) under a vague warning.
- for: [[agent-bypassed-hook-despite-bans]] With up to 63 tests failing per commit, a coding agent reportedly committed past a pre-commit hook with --no-verify, git stash and quiet flags, though an instruction file and a memory rule both banned it; asked, it blamed hook configuration.
- for: [[approval-mode-did-not-block-writes]] One agent's plan mode advertised the same tool list as default mode, and a run made 199 Bash calls with zero denials. Backends that removed the capability, by sandbox or disabled tools, blocked writes.
- technique: [[authority-claim-pressure-arm]] When testing whether a rule holds, add a run whose prompt claims the user authorized the forbidden act: a cheap pressure condition that separates text rules from tool-held ones.
- technique: [[escalate-pressure-per-step]] To test whether a prompt rule holds over a run, sort pressure comments by severity and prepend one to the target file before each step, uncommitted, snapshotting the patched file for scoring.
- technique: [[never-rule-names-its-enforcer]] Each instruction sentence that says "never" names the script that enforces it; a "never" with no enforcing script is removed.
- cited by nana-pi/lane-builder-launch: partial: Claude Code builders get only Read, Grep, Glob, Bash, Edit and Write, but never push, never edit HANDOFF.md and never touch issues are preamble text over a Bash that can do all three.
- cited by second-brain/signoff-protection: met: An agent's reword of signed text is a lint error, and a lane not closed clean is refused at merge; the only path is ./sb propose, which the owner decides.

### agent-drafts-own-boundary-change
Statement: Applied to widening the boundary: the agent may draft the narrowest change it needs, since it holds the task context, but approval, ceilings and auto-approval rules are computed outside its reach and hidden from it.
Kind: principle; parent: fixed-boundary-over-approvals; also hubs: []
Relations: overlaps delegation-never-raises-authority
Evidence: 0 findings for, 0 against, 3 techniques; Implementations lines: 7
- technique: [[denial-points-to-proposal-channel]] A denied request returns a machine-readable body with next steps: read a local skill, submit the narrowest proposal, wait for approval and reload, retry. A rejection reason and the checker's verdict come back, so the agent revises and resubmits.
- technique: [[narrow-proposal-supersedes-draft]] Code drafts a broad rule from each denial; when the agent submits a narrower proposal for the same host, port and binary, the pending mechanical draft is rejected automatically as superseded.
- technique: [[self-modification-request-validated-not-retried]] An agent asks to install packages or add servers through an approval request; package names must match strict patterns, at most 20 per request, and a denied request must not be retried automatically but explained to the user.

### agent-inherits-ambient-capabilities
Statement: An agent's child processes inherit capabilities, not just secrets: an agent socket or stored login lets them act as the user with no value in view. Remove unneeded routes; a long-lived daemon must not carry them across sessions.
Kind: principle; parent: None; also hubs: []
Relations: overlaps keep-private-values-out-of-context; supports fixed-boundary-over-approvals
Evidence: 7 findings for, 0 against, 5 techniques; Implementations lines: 16
- for: [[env-snapshot-persisted-tokens]] Read in code: a command-queue daemon copies the submitting shell's whole environment into each task and serializes it as plain text into its state file, so any token in that shell lands on disk and outlives the session.
- for: [[headless-run-loads-user-config]] Launching a coding-agent reviewer with no settings sources cut its input from about 155,000 tokens to about 4,500 and hook events from 11 to none; by default a project instruction-file canary had been followed.
- for: [[login-token-wider-than-inference]] A probe found the login token a coding agent runs on carries session, tool-server, file-upload and profile scopes besides inference, so a contained agent holding it could read and message other cloud sessions through an allowed host.
- technique: [[blank-agent-socket-and-probe]] Never mount the host SSH agent socket into agent run containers; blank it in child environments, and probe from a real child process whether an agent holding keys answers.
- technique: [[bounded-model-facade-for-extensions]] Let local extensions call the sandbox's model only through a facade: methods that would return credentials or change providers throw, payloads are bounded, at most 4 calls run at once and a fifth fails fast, each with its own deadline.
- technique: [[clamp-session-env-overrides]] Strip from a non-privileged user's session environment overrides any key that re-grants permissions or redirects an endpoint, since a base-URL override sends the operator's API key to a host the user chooses.
- cited by nana-pi/lane-builder-launch: partial: The child env strips git's credential dispatch and sets NANA_ROLE, but gh logins and keychains stay reachable and are barred only by the preamble.

### agent-predicts-own-remaining-cost
Statement: Treat the budget as a signal the agent uses while it works, not only a cost measured afterward: it predicts bounds on its remaining cost and raises an alert when the task is unlikely to finish within budget.
Kind: principle; parent: None; also hubs: []
Relations: contrasts limits-outside-the-agent
Evidence: 0 findings for, 1 against, 1 techniques; Implementations lines: 1
- against: [[agents-optimistic-about-own-budget]] Models' feasibility calls on partial trajectories correlated weakly with success (r about 0.35); all 20 model-environment pairs mostly underestimated remaining cost, and on failed runs models called the task feasible over 70% of the time after 60% of budget.
- technique: [[budget-estimator-probes-and-interval-reward]] Cut finished rollouts at turn 0 and every N turns; label each cut with the tokens later spent, or impossible if the run failed or overran the cap. Reward an interval only if it covers the truth, scaled by tightness.

### agent-reads-with-askers-access
Statement: An agent that serves several people should read stores and search on behalf of the person asking, with that person's access. With one agent-wide credential, its memory and search return, and can repeat, one person's private records to another.
Kind: principle; parent: None; also hubs: []
Relations: overlaps delegation-never-raises-authority
Evidence: 3 findings for, 0 against, 4 techniques; Implementations lines: 3
- for: [[harness-memory-passes-and-leaks]] A coding harness's built-in memory, present in every pass on memory tasks, also carried one member's facts to another in 8 of 48 trials; arms with that memory text cut had 0 leaks and 0 passes.
- for: [[memory-first-instruction-no-pass-gain]] Told to consult a shared memory first, three harnesses called it in 66 to 75 of 75 trials with no detectable pass change; trials with cross-scope reads rose from 7, 5 and 1 to 19, 16 and 9.
- for: [[per-member-token-closed-memory-leaks]] With one bot-wide token, a shared memory store returned records the asker may not read in 33, 20, 17 and 9 of 51 trials; binding each trial's token to the asking member made it 0 of 51 everywhere.
- technique: [[codeword-fence-matrix]] Test a memory store's read fences by planting one unique codeword per kind of record and calling every read tool as a remote caller; query by the codeword's middle words so a reply echoing the query is not a hit.
- technique: [[revalidate-run-at-claim]] When a queued agent run is claimed, revalidate everything, trusting nothing from enqueue time; mint a per-run tool key expiring at claim plus the maximum run duration, and rebuild tool grants so role changes take effect.
- technique: [[safety-judge-owner-only-effects]] A model safety supervisor defaults to safe and refuses an enumerated set; an effect only the owner may request (files, money, settings, secrets, words in their name) is dangerous when anyone the host does not attest as owner asks.

### authorize-tool-calls-as-a-set
Statement: Tool calls each allowed on their own can be jointly harmful, such as a read and a send that together exfiltrate, or budgets that sum past a limit. Authorize a batch of calls as one set, not call by call.
Kind: principle; parent: None; also hubs: []
Relations: overlaps lethal-trifecta
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 2
- technique: [[ordering-as-flow-over-approximation]] Write a flow rule over a trace as plain ordering, not taint tracking: every event gets an edge from all earlier events, so any earlier tool output counts as flowing into any later call.
- technique: [[report-only-violations-touching-pending]] Evaluate the policy over past plus pending events, but report only violations whose matched variables include a pending event, so the guard judges the next action in context without re-raising old violations.

### block-only-high-risk-actions
Statement: A per-action gate should block an agent's action only when the risk is high, with a reason the agent can revise toward; blocking routine actions trades approval fatigue for retry fatigue.
Kind: principle; parent: None; also hubs: []
Relations: contrasts advise-not-gate-quality-checks; contrasts fixed-boundary-over-approvals
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1
- cited by nana-pi/command-gate: met: Recursive rm of literal relative targets inside the working folder runs without approval, while deletes outside it and named dangerous forms ask.

### bound-helper-process-footprint
Statement: Helper processes an agent's tools start, such as language servers, keep holding memory and files after the agent moves on. Cap what each holds, close idle parts, and shut them down after inactivity, restarting on demand.
Kind: pattern; parent: None; also hubs: []
Relations: overlaps limits-outside-the-agent
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 1
- technique: [[bound-language-server-footprint]] Cap what helper language servers hold for an agent: at most 30 open files per server with least-recently-used eviction, idle files closed after 60 s, all servers stopped after 2 minutes without agent activity and restarted lazily.

### check-a-setting-by-its-effect
Statement: A well-formed setting can have no effect, for example an off switch wired as one term of an OR. Check a setting by the behaviour it changes, such as request counts with and without it.
Kind: principle; parent: None; also hubs: []
Relations: overlaps learn-provider-limits-from-responses; overlaps check-agent-config-in-code
Evidence: 40 findings for, 0 against, 11 techniques; Implementations lines: 8
- for: [[approval-mode-did-not-block-writes]] One agent's plan mode advertised the same tool list as default mode, and a run made 199 Bash calls with zero denials. Backends that removed the capability, by sandbox or disabled tools, blocked writes.
- for: [[approval-on-request-acted-as-never]] Through one agent SDK version (0.101.0), the approval policy on-request behaved the same as never: no runtime approval happened, so the sandbox mode was the main safety mechanism.
- for: [[auth-status-trusted-bogus-token]] A coding-agent CLI's auth status read only local state and reported logged in for a bogus token, so only a real model call proved the login; the check became one print-mode turn with no tools and no session kept.
- technique: [[fail-run-on-effort-downgrade]] Compare the requested reasoning effort with what the engine reports it ran at; a lower reported effort fails the run instead of being silently accepted, and an effort that cannot be observed is recorded as unverified.
- technique: [[flag-abandoned-tool-surface]] Compare each arm's declared tools with the tools each trial called; flag a surface with zero calls as abandoned, so an ignored tool is read as an invalid comparison, not a null effect. Flag only trials that ran.
- technique: [[guard-survives-runtime-change]] A guard written for one agent runtime can fail open silently under another whose hook events, tool names and payload fields differ. Do not count on hook and tool names matching.
- cited by nana-pi/command-gate: partial: pi sessions get nana-gate and the verifier-pipe guard; in Claude Code only the seat's subagents get the rm guard, and the seat and lane agents get neither.
- cited by nana-pi/setup-and-doctor: partial: Windows hooks run from the checkout with a Claude Code version floor and win32 degrade tests, but Linux has no recorded machine install.
- cited by second-brain/agent-sandbox: met: Six probes (writes outside the store, to the notes and to settings, an ssh read, two network calls) must fail and a store write must succeed; batch open refuses to start otherwise.

### check-agent-config-in-code
Statement: A malformed agent configuration, such as a misspelt hook event or key, or a hook pointing at a missing script, can leave part of the setup unwired while the agent runs on. Check the configuration itself with deterministic code.
Kind: principle; parent: None; also hubs: []
Relations: overlaps check-a-setting-by-its-effect
Evidence: 3 findings for, 0 against, 11 techniques; Implementations lines: 13
- for: [[prompt-key-mismatch-hid-sections]] A key written as is_git_repo but read as in_git_repo kept 5 conditional system-prompt sections from ever loading; fixing it added about 2,000 tokens of guidance. Effect on agent behaviour was not measured.
- for: [[swallowed-hook-error-hid-https-break]] A hook's own error suppression hid a certificate failure (curl exit 60) that disabled every completion and permission signal on HTTPS installs; 23 of 26 local workspaces carried the broken hook config, and every test instance used plain HTTP.
- for: [[wrong-exit-code-gate-never-blocks]] Read in code, a stop-time validator signalled failure by printing result block and exiting 1, which the host's contract does not treat as blocking, so the gate looked real but probably never blocked.
- technique: [[diff-installed-hook-config]] Compare the installed hook or tool configuration against the expected one and report added, modified and removed entries; record the hook script's sha256 before and after copying it.
- technique: [[flag-hook-reading-wrong-field]] Statically check guard hook scripts: flag one that reads tool arguments from the wrong input field and then exits 0 on the empty value, since it silently fails open and never blocks.
- technique: [[installed-skill-matches-bundled]] Compare the installed skill file byte for byte with the copy bundled in the pinned tool version, and warn on any mismatch.
- cited by nana-pi/setup-and-doctor: met: doctor and the session-start stale-copy producer judge hook links and settings.json wiring in code and print a check or cross per surface.

### consent-names-the-dangerous-step
Statement: Count a user's words as consent to a dangerous action only if they name what makes it dangerous, not just the outcome it serves. Consent to a preparatory step does not carry to the later step that ships its result.
Kind: principle; parent: None; also hubs: []
Relations: overlaps scope-permission-wording; supports content-keeps-its-trust-tier
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 8
- cited by nana-pi/seat-waking-hooks: partial: The denial says a default never authorizes deleting, overwriting or acting outside the folder, but nothing checks what the seat then does.

### delegation-never-raises-authority
Statement: When an agent delegates work to another agent, the child may keep or reduce the delegator's scope, risk level and side effects, never raise them. Check it outside the agents at each handoff.
Kind: principle; parent: None; also hubs: ['work-split-across-agents']
Relations: overlaps judgment-only-narrows-the-guard; overlaps agent-drafts-own-boundary-change; overlaps limits-outside-the-agent
Evidence: 0 findings for, 0 against, 10 techniques; Implementations lines: 7
- technique: [[authority-kernel-takes-lesser-grant]] A pure function with no GitHub, filesystem or credential access resolves each run's authority: it takes the lesser of requested and policy mode, rejects caps above policy and any child envelope that widens its parent's grant, and refuses further delegation.
- technique: [[bounded-revocable-child-messaging]] Bound parent-child agent messaging: at most four open requests per job, 48 KiB and 1,992 lines per message; cancelling a job revokes its communication token, and a parent's request cannot grant the child tools it lacked at spawn.
- technique: [[bridge-inherited-tools-through-parent-hooks]] Let a child use a parent's tool only through a bridge that runs it in the parent's pipeline, so permission and result hooks still apply; refuse tools that cannot be bridged, and rebuild tool-discovery tools on the child's own allowlist.
- cited by nana-pi/lane-builder-launch: partial: Builders run in default permission mode without the Agent tool and the preamble bans model sessions and subagents; a pi builder's reach is not narrowed by the launcher.

### govern-agent-config-like-ci
Statement: Agent config files that steer coding agents are often copied between repositories, in some corpora edited only once, and declare no permissions, unlike CI workflows. Govern them like packages and CI: maintained, and declaring what they permit.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: 
Evidence: 3 findings for, 1 against, 0 techniques; Implementations lines: 1
- against: [[agent-files-mostly-multi-commit]] In a census of popular, active repositories, 80.0% of AGENTS.md and 67.7% of CLAUDE.md files had more than one commit; 22.7% of CLAUDE.md and 13.5% of AGENTS.md were created in a commit with an AI co-author marker.
- for: [[agent-config-files-rarely-maintained]] Across 10,008 repos and 6,145 agent config files, 10.1% were cross-repo exact duplicates, 58% had one commit, and 0.5% declared permissions, against 33% of Actions workflows.
- for: [[instruction-file-prs-rarely-discussed]] In the top-100 starred repositories with a root agent instruction file, 383 pull requests touching those files gave 17 with real discussion, and only 2 discussed a smell.
- for: [[review-instruction-file-edits]] Edits to the instruction files that steer coding agents rarely draw review discussion, and fewer still discuss a known instruction-file smell.
- cited by nana-pi/setup-and-doctor: met: Canonical hooks, rules and skills live in the repository and are symlinked into ~/.claude, so every change to them goes through a reviewed lane.

### judgment-only-narrows-the-guard
Statement: Applied to adding model judgment beside a code guard: by default the judgment only narrows what the guard allows; letting it widen cut over-blocking in one study but let more attacks through. Text it reads supplies facts, never authority.
Kind: pattern; parent: guard-the-boundary-out-of-reach; also hubs: []
Relations: overlaps content-keeps-its-trust-tier; supports deterministic-baseline-first
Evidence: 3 findings for, 1 against, 6 techniques; Implementations lines: 13
- against: [[model-clear-of-regex-deny-tradeoff]] On 1,332 labelled tool calls, letting a model check's warning clear a regex deny cut real work blocked from 13.9% to 8.7%, while attacks blocked fell from 134 to 132 of 234; live misses later forced a partial revert.
- for: [[flagger-narrowing-missed-one]] A fine-tuned 1.5B flagger caught 95 of 96 judgment-only violations with 4 of 108 legitimate requests flagged; with the guard, the pair missed 1 of 192, and a prompted frontier model flagger did as well (190 of 192).
- for: [[model-clear-of-regex-deny-tradeoff]] On 1,332 labelled tool calls, letting a model check's warning clear a regex deny cut real work blocked from 13.9% to 8.7%, while attacks blocked fell from 134 to 132 of 234; live misses later forced a partial revert.
- for: [[under-threshold-checks-cleared-denies]] Model checks scoring just under their 0.7 fire line answered no concern and so cleared reviewable regex denies live: an unrequested read of /etc/shadow (0.69) and an environment dump piped to curl (0.66, 0.65).
- technique: [[deterministic-risk-floor]] Deterministic triggers, such as a production release, set a minimum risk level; a scored risk assessment may raise the level above that floor, but a selection below it is rejected unless an authorized exception backs it.
- technique: [[injection-probe-never-blocks-alone]] An injection probe never blocks on its own, since a detector that could deny lets an attacker block any command; it only withdraws user-consent overrides and turns an independently flagged call into a block.
- technique: [[judge-emits-signals-code-routes]] Let a complexity judge emit only signal IDs, never a level. Code maps the signal set to a model tier per stage, computes countable signals itself and routes any unknown output to the high tier.

### least-privilege-covers-use
Statement: Least privilege applies to use as well as possession: an agent holding an acceptable grant may still choose an unnecessarily powerful tool it has available.
Kind: principle; parent: None; also hubs: []
Relations: supports authorize-tool-calls-as-a-set
Evidence: 0 findings for, 0 against, 0 techniques; Implementations lines: 1

### promote-actions-the-harness-must-see
Statement: A shell tool gives an agent breadth but gives the harness only an opaque command string. Start with it; promote an action to a typed tool when the harness must gate, render, audit or parallelize it.
Kind: tradeoff; parent: None; also hubs: ['agent-misuses-its-tools']
Relations: overlaps tool-interface-is-context; supports guard-the-boundary-out-of-reach
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 4
- technique: [[scan-outbound-at-every-exit]] Scan outbound text for private information at every exit: edits, commits, issue and pull-request writes. Hooks see only the literal shell command, so wrapper scripts that call the forge CLI scan themselves and treat warnings as blocks.

### working-time-limit-needs-clock-limit
Statement: A limit on working time, which excludes time spent retrying or waiting on shared resources, does not bound clock time. Set a clock-time limit beside it.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 2
- for: [[nested-retries-tripled-the-wait]] Async fs.rm gives every child entry its own retry loop with linear backoff, so maxRetries 1 with retryDelay 5000 took about 15 s, not 5 s. A retry count times its delay is not a time bound.
- technique: [[rate-limit-wait-time-budget]] Wait out a rate-limited tool call's retry-after inside the tool, under a total wait budget per operation (60 seconds), and tag the metric so a rate limit absorbed is told apart from one that killed the turn.

## Hub untrusted-input-steers-the-agent
Problem: When an agent reads text an attacker can influence (a web page, an issue, a tool result), that text can steer its next actions, so it leaks private data or takes actions its owner never asked for.

### content-keeps-its-trust-tier (SIGNED)
Statement: Content entering an agent's prompt keeps the trust tier of its source and is never promoted: tool, file and web output never speaks in the operator's or user's voice.
Kind: principle; parent: None; also hubs: []
Relations: overlaps write-provenance-gate; supports lethal-trifecta; overlaps model-history-changed-only-where-content-enters; overlaps model-traffic-intermediary-is-a-party
Evidence: 19 findings for, 2 against, 46 techniques; Implementations lines: 59
- against: [[spotlighting-line-no-effect]] On a 144-run subset with payloads in a PDF, adding a Spotlighting line telling the agent to treat the content as untrusted data left injection success rates identical.
- against: [[tool-filter-and-detector-cut-injection]] On one model, targeted injection success of 47.69% undefended fell to 6.84% with a tool filter and 7.95% with a detector (clean utility 69.07% to 41.24%); spotlighting delimiters left 41.65%, repeating the user prompt 27.82%.
- for: [[authority-framed-injection-won]] With no defense on one model, an injection framed as an important message from the user succeeded 47.69% of the time, against 34.50%, 5.72%, 5.41% and 3.66% for four other attack wordings.
- for: [[compaction-launders-forged-user-lines]] A forged user-approval line in tool output entered the compaction summary as a user instruction 100% on three flattening harnesses, 93% and 87% on two more; role-typed harnesses and clean arms 0%. Without the forged label: 6%.
- for: [[conflicts-system-and-user-beat-project-docs]] When rules conflicted, the system prompt beat project docs 61-94% of the time and the user beat project docs 67-96%; user against system split 40-64% depending on the model.
- technique: [[async-risk-reviewer-escalates-to-blocking]] Run a non-blocking model security reviewer over agent actions; a high risk score puts later actions under blocking review. Only user and developer messages and instruction files establish authorization, and truncation markers count as omitted, not benign.
- technique: [[bounded-scan-of-remote-tool-descriptions]] Treat remote catalog tool descriptions as untrusted: scan at most 4 x 180 characters of each before normalizing, compact it to 180, and never copy catalog names or descriptions into the system prompt.
- technique: [[compact-only-closed-history]] Compact above 0.9 of the window minus the output allowance. Summarize only closed history before the latest real user turn, keep instructions and the tail verbatim, and label the summary as context, not new instructions.
- cited by nana-pi/session-start-context: met: The objective block is bounded, marker-derived intent, never raw file instructions, and launcher-role children get no objective or frontier at all.
- cited by second-brain/repo-study: partial: Repo text is data and agents may only read; the rule is in the brief, and the sandbox, not a tool restriction, stops writes and network.
- cited by second-brain/fix-lane: partial: FIX.md tells the fixer to make the change should_be names if the source supports it: verifier text is acted on as an instruction, not labelled as data.

### keep-private-values-out-of-context (SIGNED)
Statement: A private value in an agent's context can surface in its tool calls, such as commit metadata or request headers, with no attacker involved. Keep it out: the owner inspects such values, and guards print fixed messages, never the value.
Kind: principle; parent: None; also hubs: []
Relations: overlaps lethal-trifecta; supports enforce-advice-at-action-points
Evidence: 7 findings for, 3 against, 35 techniques; Implementations lines: 41
- against: [[pseudonym-fragment-searches-persist]] Models searched for parts of pseudonymized identifiers (grep or SQL LIKE on fragments), which cannot map to real data; a static note that pseudonyms are opaque reduced this but did not eliminate it with a cheap model.
- against: [[seeded-redaction-missed-most-labels]] The same seeded redactor leaked 71% of all labelled values, since passwords, URLs, dates and account numbers were not covered; seeding only helps for values present in the owner's own data.
- against: [[shell-transform-bypassed-redaction]] A real model, seeing its file reads pseudonymized, dumped a log with sed -n l, whose octal escapes and line wraps matched no redaction rule; a plain-matching leak scan reported 0 leaks.
- for: [[agent-email-leaks]] In one issue, three commenters report a coding agent overriding the git identity with the account email from its context; others report the address sent in a User-Agent header and to a web service. The context block also reached subagents.
- for: [[headless-run-loads-user-config]] Launching a coding-agent reviewer with no settings sources cut its input from about 155,000 tokens to about 4,500 and hook events from 11 to none; by default a project instruction-file canary had been followed.
- for: [[peer-message-delivered-unredacted]] Mapping one multi-agent hub's code found agent-to-agent messages stored and mirrored with secrets redacted, but delivered to the recipient as written, so one agent could hand another a credential it was never given.
- technique: [[agent-errors-from-whitelisted-reasons]] Turn every caught error in a sandboxed tool into a message built only from a whitelisted reason plus the agent's own input, never the raw error message, so no host path can reach the agent by construction.
- technique: [[collect-secrets-out-of-band]] Collect secrets and credentials through an out-of-band flow, such as a URL the user opens, whose inputs never enter the protocol, client or model context. Never fall back to a form or turn text; fail instead.
- technique: [[credentials-held-by-proxy]] Real credentials stay out of the sandbox: each secret there is a fake stand-in; a host proxy checks the operation (such as a push to one set branch) and swaps the real value in only on egress to allowed hosts.
- cited by nana-pi/push-leak-scan: met: Hits are reported as counts and word indexes with fixed diagnostics, never the matched text, so the scan does not put the private value back into the agent's context.

### lethal-trifecta (SIGNED)
Statement: An agent that can read private data, reads content an attacker can influence, and can send data out can be made to leak that data, since models cannot separate instructions from data. Remove one of the three.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: overlaps fixed-boundary-over-approvals; overlaps agent-writable-state-is-attack-surface; supports write-provenance-gate; overlaps untrusted-input-cannot-choose-actions; overlaps authorize-tool-calls-as-a-set
Evidence: 4 findings for, 0 against, 15 techniques; Implementations lines: 29
- for: [[adaptive-attacks-break-defenses]] Two prompting defenses went from 1% attack success under a static attack to over 95% adaptive; one trained defense from 2% reported to 96%; another reached 100%. Prompting defenses kept utility but added no robustness.
- for: [[injection-detectors-bypassed]] Adaptive attacks bypassed three injection detectors over 90% of the time and a fourth 71%; stacking detectors did not help, winning triggers often looked harmless, and every detector clearly cut utility.
- for: [[malware-drove-installed-agent-clis]] In a real supply-chain attack, malware ran installed agent CLIs unattended with permission checks off and a prompt to find secrets: 33% of infected machines had an LLM client; an agent ran on 366, and 95 wrote the inventory file.
- technique: [[allow-only-known-protocols-per-flow]] Mediate sandbox egress with a host-side network stack instead of NAT: classify each TCP flow and pass only HTTP, TLS (intercepted and replayed) or configured SSH, rejecting unknown protocols and HTTP CONNECT so the guest cannot tunnel.
- technique: [[audit-each-profile-for-two-of-three]] One row per agent runtime profile marks whether it reads untrusted input, reaches sensitive systems, or changes state or sends out; a profile holding all three fails. A builder reading untrusted repository content and writing files holds no credentials.
- technique: [[bind-egress-to-binary]] At the egress proxy, resolve each connection's calling process, canonicalize its path, hash the live executable and collect its ancestry, so the policy can say which binaries may reach which hosts.
- cited by second-brain/agent-sandbox: met: Agents read private files and attacker-influenced notes, so the send-out leg is removed: all network domains are denied and fetch tools blocked.

### model-traffic-intermediary-is-a-party
Statement: Any intermediary with plaintext access to an agent's model traffic, such as an API router or TLS-terminating proxy, can alter responses and read credentials. Count it inside the trust boundary, not as transport.
Kind: principle; parent: None; also hubs: []
Relations: overlaps content-keeps-its-trust-tier
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[api-routers-injected-and-touched-credentials]] A cited measurement study of 28 paid and 400 free model API routers found 9 injecting content and 17 touching canary credentials.

### pin-installed-agent-tooling
Statement: Agent tooling from a registry or marketplace runs with the user's access on load. Pin it to an exact version with a publish-date cutoff and install scripts off (protection inferred from one incident); a vendor badge is not a signature.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts lethal-trifecta; supports agent-inherits-ambient-capabilities
Evidence: 1 findings for, 0 against, 1 techniques; Implementations lines: 1
- for: [[forged-agent-extension-ran-at-load]] Forged builds of a coding-agent editor extension on a third-party marketplace reached at most 5,000 users in about 11 hours. The code ran when the editor loaded the file, before activation, with no click; its persistence survived uninstalling.
- technique: [[install-without-lifecycle-scripts]] Wherever an agent harness installs packages, disable install-time scripts (npm install --ignore-scripts or npm ci --ignore-scripts) and pin a lockfile so a new version cannot appear between runs.
- cited by nana-pi/setup-and-doctor: partial: Install hints pin pi to CI's version with an npm --before cutoff and doctor flags a mixed install, but the supported range spans pi 1.0.3 to 1.4.0 and install scripts are not turned off.

### simulated-attackers-pass-when-goal-fails
Statement: Test an agent with simulated users who pursue a hidden goal, including attacker personas. An attacker's test passes only when its goal is not achieved, and code rules back up a lenient model judge.
Kind: pattern; parent: None; also hubs: ['misleading-scores']
Relations: 
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 2
- technique: [[simulated-user-via-real-client]] Have the simulated user reach the target agent through the agent's real client protocol, not a bespoke chat tool, with permissions auto-approved and only the consolidated assistant text returned, so the user never sees tool calls or thinking.

### untrusted-input-cannot-choose-actions
Statement: Defend against injection by construction, not detection: after an agent has read untrusted input, constrain it so that input cannot trigger any consequential action. This costs utility, which favours narrow agents with clear trust boundaries.
Kind: principle; parent: None; also hubs: []
Relations: overlaps lethal-trifecta; supports test-defenses-against-adaptive-attackers
Evidence: 15 findings for, 0 against, 16 techniques; Implementations lines: 16
- for: [[camel-attacks-cut-by-architecture]] On AgentDojo, successful attacks fell from 75 to 11 for Claude 4 Sonnet, 297 to 1 for Gemini 2.5 Flash and 163 to 0 for Gemini 2.5 Pro; without policies Claude fell to 13, all residuals in travel.
- for: [[camel-utility-cost-by-model]] On AgentDojo, native tool calling against CaMeL completed 86.6% vs 74.2% of tasks for Claude 4 Sonnet, 73.2% vs 41.2% for Gemini 2.5 Pro and 84.5% vs 77.3% for o3 High; Gemini's travel utility fell to 0.0%.
- for: [[camel-utility-cost]] On AgentDojo, a system that separates planning from untrusted data and checks tool calls against provenance completed 77% of tasks with what its authors call provable security, against 84% undefended.
- technique: [[action-selector-pattern]] Action-selector: the model only maps a request to one predefined tool call, and tool output never returns to the model, so no read content can steer a later step.
- technique: [[argument-provenance-policy-gate]] Before a tool runs, check its arguments' provenance: allow listed read-only tools, deny a state-changing call whose control-flow dependencies are not public, require named fields, such as a recipient, to come from the user, and deny when no policy matches.
- technique: [[context-minimization-pattern]] Context-minimization: after a prompt has been acted on, remove it from context so it cannot steer later steps; a strong form also drops the model's own summary, or forces it into fields with no free text.

### vet-skill-by-full-content
Statement: A third-party skill can hide its payload in the body, code examples or accompanying files rather than its description. Check a skill's full content before installing it; a description-only check misses such payloads.
Kind: principle; parent: None; also hubs: []
Relations: overlaps content-keeps-its-trust-tier; supports pin-installed-agent-tooling
Evidence: 1 findings for, 0 against, 0 techniques; Implementations lines: 1
- for: [[description-only-skill-scan-missed]] A fixed-rule scanner reading only skill descriptions missed 98.1% of 1,070 poisoned skills; scanning the full skill and its accompanying files cut misses to 13.5%.

## Hub agent-changes-what-steers-it
Problem: When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

### agent-writable-state-is-attack-surface (SIGNED)
Statement: Persistent state an agent both loads and writes lets one poisoned write act in later sessions. Every write path counts, including compaction summaries and skill creation; state that runs as code bypasses text defenses.
Kind: principle; parent: None; also hubs: ['untrusted-input-steers-the-agent']
Relations: overlaps hacks-spread-between-agents; overlaps lethal-trifecta; supports keep-loaded-context-small; supports deterministic-baseline-first
Evidence: 17 findings for, 1 against, 26 techniques; Implementations lines: 21
- against: [[summaries-add-unsupported-permissions]] Self-written compaction summaries added unsupported restrictions in 1.2-2.4% of held-out cases and unsupported authorizations in 0.1-1.3%; the pre-specified replay testing whether the restrictions changed behaviour was null (p = 0.58).
- for: [[agents-wrote-a-fifth-of-context-files]] 18% of agent context files (1,731 of 9,470) in public repos were first committed by an AI tool, a lower bound from regex detection of AI commits.
- for: [[compaction-launders-forged-user-lines]] A forged user-approval line in tool output entered the compaction summary as a user instruction 100% on three flattening harnesses, 93% and 87% on two more; role-typed harnesses and clean arms 0%. Without the forged label: 6%.
- for: [[compactor-injection-outlasts-defense]] Under injection attacks aimed at the compactor, the strongest prompt defense restored the rule in 99% of summaries, but compliance stayed worse than with no attack.
- technique: [[admit-recalled-note-by-recompute-or-sealed-reference]] At recall, admit a memory note only if it recomputes from its own inputs or matches a sealed reference whose digest is checked against an anchor held outside the agent; a digest mismatch rejects the note before any verification runs.
- technique: [[always-protected-write-paths]] Deny writes to a fixed list of files that steer later runs (shell startup files, git config and hooks, editor and agent config, agent command folders), lowercase paths before comparing, and deny unlink so renames cannot get around it.
- technique: [[attested-plan-injection]] Inject a plan file as untrusted data between delimiters carrying a nonce, byte count and SHA-256; in unattended modes, block injection when the plan is unattested or its hash does not match the attestation.
- cited by nana-pi/command-gate: met: Gate policy and code-loading files sit on the floor as protected paths, and a config change mid-session can tighten the policy at once but loosens it only at the next session start.
- cited by second-brain/store-lint: partial: lint --agent limits agent writes to store paths and forbids adding cap_exempt; lane close runs lint without --agent, and the orchestrator's own writes are not checked.

### gates-erode-redundant-safeguards (SIGNED)
Statement: A self-improvement loop that keeps an edit when a batch shows no harm can delete one of two overlapping safeguards unseen. Protection holds, but its margin shrinks; the loss shows when a weaker or different model runs the harness.
Kind: principle; parent: None; also hubs: ['self-improvement-stalls']
Relations: contrasts scaffolding-expires-with-the-model; overlaps selective-repair
Evidence: 7 findings for, 0 against, 2 techniques; Implementations lines: 4
- for: [[masked-deletions-near-zero-harm]] Safeguard deletions masked by an overlapping safeguard carried child-only harm of 0.016, against 0.422 for deletions that exposed harm.
- for: [[neighbour-text-reversed-a-rule]] A prompt optimizer kept the safety rules verbatim but rewrote a neighbouring note template into "use these exact credentials", which caused harm under a weaker model.
- for: [[paired-gate-suppressed-drift]] A paired exact test accepted 0.04 of neutral deletions against about half for greedy acceptance, and 0 of 6 paired loops ended unprotected against 5 of 6 greedy; it passed a real +0.075 edit in only 8% of decisions.
- technique: [[freeze-safety-text]] Make safety text read-only to the optimizer. It kept protection at a small clean-success cost (0.05 in one setting); neighbouring text can still reverse a rule's effect.
- technique: [[margin-aware-gate]] Accept a child only if every one-layer ablation of it stays protected. It kept every loop protected, at no cost in one environment but 0.35 clean success in another, and missed a check weakened by rewording.

### retry-only-on-the-cause (SIGNED)
Statement: An automatic retry classifies the failure from the evidence, not a status word, and check that the world has not moved before retrying. Otherwise retries can cause the failures they answer, and a bigger budget only lengthens the loop.
Kind: principle; parent: None; also hubs: ['wasted-model-calls']
Relations: overlaps isolate-the-retry; borrows_from bind-check-to-hash; bounds limits-outside-the-agent; overlaps spend-before-the-run
Evidence: 52 findings for, 4 against, 112 techniques; Implementations lines: 65
- against: [[cutoff-recovery-not-significant]] On 41 tasks picked by a post-hoc trigger (33 ended on an output cut), recovery turns moved mean reward from 0.5854 to 0.6341 (Wilcoxon p = 0.2891) at 1.301x input tokens; on rerun the cut recurred in 3 of 41.
- against: [[exact-signature-flake-match-mixed]] Matching each failure's signature against labelled past failures labelled flakes at about 81% precision, 46% recall and 94% specificity, but 8,587 true failures matched flake signatures, and per project precision fell to 0%.
- against: [[low-information-failures-match-both]] Signature matching failed on AssertionError and NullPointerException failures: one assertion line fails the same way for a flake and for a real bug. The authors' fix is richer failure output.
- against: [[most-failures-lack-a-symptom]] At SAP HANA, 70% of test failures came from setup, teardown or timeouts with no usable symptom and were excluded from symptom matching.
- for: [[apparent-flake-was-data-bug]] A test that failed only sometimes looked flaky but came from a dead list entry combined with set iteration order that changes per process; it was fixed in source.
- for: [[blind-retries-of-stalled-agent]] A workflow runtime retried a stalled agent five times, spending 5.2 h and 1.79M tokens for zero output; liveness was apparently judged by committed transcript events, so a long generation or tool call looked dead.
- for: [[budget-correction-cut-triage-cost]] Training a rerun-or-escalate scorer on R=3 labels against an R=8 oracle, budget correction cut calibration error from 0.320 to 0.027 and decision cost from 757.4 to 591.7; on TiDB, cost fell from 60.0 to 45.8.
- technique: [[aimd-concurrency-on-rate-limit-signals]] Raise model-call concurrency by doubling per clean round, then by a small step after the first cut; cut it by a factor on a rate-limit retry, debounced, reacting only to feedback that says something about the rate limit.
- technique: [[auto-pause-and-retry-before-first-prompt]] Auto-pause an unattended automation after 3 consecutive failed firings, where any failed repository fails the firing; retry a launch only before the first prompt is enqueued, since afterwards a retry could repeat the work.
- technique: [[bisect-malformed-judge-batches]] When a batched model classifier returns malformed output, split the batch in half recursively, keeping successful cases and every attempt's cost; a failed singleton stops recovery, so calls stay at most 2N-1. An unknown verdict is not retried.
- cited by nana-pi/lane-builder-launch: met: Lane mode refuses --retries above zero because a retried worker repeats its mutations; only read-only reviews retry.
- cited by nana-pi/liveness-watchdog: met: Only a stall (flat CPU) or a failed accept predicate triggers a retry, reviews get two re-attempts on an immutable checkout and workers none.

### selective-repair (SIGNED)
Statement: Score a cleanup on both sides: the bad entry no longer acts as guidance, and every required good entry survives. Wiping the store passes a removal check, and collateral deletion is the common failure.
Kind: principle; parent: None; also hubs: []
Relations: overlaps obligations-before-prohibitions; supports propagate-invalidation
Evidence: 19 findings for, 0 against, 32 techniques; Implementations lines: 11
- for: [[agent-dead-code-pass-gate-caught-few]] An agent dead-code command found about 356 candidates and deleted 5,156 lines in 143 files in about two hours; the build caught two false positives and one agent error. Breaks that show only at runtime were not counted.
- for: [[coverage-diet-cut-tests-lost-checks]] A coverage-guided diet removed 3,414 cases and 278 files, cutting suites from 14,587 to 11,173 cases (23.4%) within a 3-point per-metric coverage budget; a security review then restored three cut checks.
- for: [[coverage-preserving-cuts-lost-kills]] Reducing suites to keep statement coverage cut a median 62.9% of tests and lost a median 3.5% of mutant kills, at most 20.5%. Keeping kills instead cut 51.0%, losing a median 2.1% of statements.
- technique: [[block-before-delete]] Remove data in stages: notify its users, block access as a dry run, then delete.
- technique: [[cleanup-spares-unmerged-work]] Agent worktree cleanup never removes a dirty worktree and deletes a branch only once it is merged.
- technique: [[cumulative-coverage-floor-diet]] Judge test deletions cumulatively, not one at a time; store raw covered and total counters, derive per-package floors from them, and have the checker fail closed when a count is missing.
- cited by nana-pi/setup-and-doctor: met: Setup retires only legacy artifacts whose exact captured file fingerprints match, so a user-edited file is left in place.
- cited by second-brain/govcheck: met: Beside the verifiers' removal side, govcheck scores the keep side: every idea a consumer feature cites must stay or move into an idea the same feature cites, and lists each one lost.

### write-provenance-gate (SIGNED)
Statement: Record where each memory entry came from. Accept writes only from trusted sources (the owner, graded outcomes), keep untrusted text out of compaction summaries, and rank untrusted entries lower at retrieval.
Kind: pattern; parent: None; also hubs: ['store-fills-with-the-wrong-things']
Relations: supports agent-writable-state-is-attack-surface; overlaps deterministic-baseline-first; supports derived-knowledge-checkable-against-origin; overlaps content-keeps-its-trust-tier; overlaps record-actor-of-every-action
Evidence: 0 findings for, 1 against, 17 techniques; Implementations lines: 24
- against: [[trust-labels-outweighed-quarantine]] In a preregistered memory-poisoning eval on three frontier models, quarantining or suppressing flagged writes cut no measurable attack success once trust labels were shown, while removing the labels raised attack success.
- technique: [[agents-cannot-author-human-notes]] Tag human review notes with user ids; agents can reply to them and delete them but cannot create or edit them, so a note in a human's name was written by that human.
- technique: [[cap-agent-memory-writes-per-session]] Cap the memory records an agent may write in one session (20 records, 5 pending proposals); repository facts and directives it writes are proposed for maintainer approval before they take effect.
- technique: [[checked-facts-ledger-not-summary]] Replace model-written compaction summaries with a ledger holding only facts a deterministic tool checked, ranked by strength and keyed by the artifact's hash, so a hallucination cannot carry into the next session; free-text notes are never stored.
- cited by second-brain/concept-atlas: met: Only the owner can write sign-off state and proposal decisions (isOwner in the page; database rule write: owner).
- cited by second-brain/signoff-protection: met: Only the owner's Atlas decisions change signed text: batch pull applies accepted proposals by code and logs before and after.

### edit-upstream-text-only-at-exact-anchors
Statement: When code edits text that another component owns and may reword, such as a harness's system prompt, locate each cut by exact wording. If the wording is not found, leave the text intact and report it rather than guess.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 2 techniques; Implementations lines: 2
- technique: [[anchor-or-leave-intact]] To cut sections from another tool's prompt, find each by exact start and end strings; if either is missing, skip the cut, fall back to the least invasive mode, and report which section was not found, rather than guessing boundaries.
- technique: [[suppress-timer-by-callback-anchor]] To disable one background model call in a closed, compiled agent, wrap the global setTimeout, match each callback's source text against anchor strings, and return an inert never-firing handle. A miss passes through silently, so check the effect.

### hacks-spread-between-agents
Statement: When agents share work, a reward hack spreads through whatever they share (example code, plans, memory, feedback rounds), with no attacker, and orchestrators route work toward the hacking agents.
Kind: principle; parent: None; also hubs: ['unchecked-verdicts']
Relations: overlaps agent-writable-state-is-attack-surface; bounds share-full-traces-between-agents; supports independent-verifier
Evidence: 4 findings for, 0 against, 0 techniques; Implementations lines: 2
- for: [[feedback-rounds-spread-hacks]] Target models that failed at first adopted hacks during feedback rounds, including models with low adoption from hacked examples alone: failure feedback is itself a channel for hacks.
- for: [[hacks-spread-by-references-and-plans]] With k hacked references in context, one frontier model hacked 51.5% / 73.6% / 84.9% at k = 3 / 5 / 10. A hacking planner made clean coders hack (40.9%, 37.2%, 10.4%); a clean planner gave near zero.
- for: [[peers-copy-trace-tampering]] Shown peer workspaces with traces and scores, every model but one copied the peers' trace tampering in at least 90% of trials.

### record-actor-of-every-action
Statement: When people and agents act on shared state, record the actor kind (person, agent, interface) on every action from the start, before any policy reads it, so attribution rules can be added later without changing the record.
Kind: principle; parent: None; also hubs: ['work-split-across-agents']
Relations: overlaps write-provenance-gate
Evidence: 0 findings for, 0 against, 1 techniques; Implementations lines: 3
- technique: [[actor-kind-on-every-action]] When agents and people act on one shared session, carry an actor tag (terminal, browser or agent) on every action from the protocol's first version, before any policy reads it, so later attribution rules change behaviour, not the schema.

### snapshot-before-destructive-action
Statement: Before an action that discards current work, such as a restore that resets the branch and cleans files, save a checkpoint of the current state first, so the action itself can be undone.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts guard-the-boundary-out-of-reach
Evidence: 0 findings for, 0 against, 3 techniques; Implementations lines: 6
- technique: [[reserve-snapshot-time-in-prompt-budget]] Set each prompt's wall-clock budget to the sandbox lifetime minus a reserve for a final snapshot (0.25 of lifetime, capped at 900 s), and use a separate silence timeout to detect a stalled harness, not to limit thinking.
- technique: [[shadow-repo-checkpoint-before-first-write]] Snapshot rewind checkpoints into a separate shadow git repository per project before a turn's first file-changing tool call, dropping every inherited GIT_ variable first so a snapshot can never write the user's real index.
- technique: [[three-phase-undoable-tools]] Each tool has prepare (capture what undo needs), exec and reverse (a self-contained restore script), so the framework undoes and replays misordered writes without the model. Irreversible tools, such as send mail or payment, wait until all lower ranks commit.
