# Pack for theme "Agent boundaries" (agent-boundaries)

Scope: see review/themes/theme-definitions.md. Ideas are grouped by their problem hub for context.

## Hub agent-changes-what-steers-it
Problem: When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it.

### agent-writable-state-is-attack-surface (SIGNED)
Statement: Persistent state an agent both loads and writes lets one poisoned write act in later sessions. Every write path counts, including compaction summaries and skill creation; state that runs as code bypasses text defenses.
Kind: principle; parent: None; also hubs: ['untrusted-input-steers-the-agent']
Relations: overlaps hacks-spread-between-agents; overlaps lethal-trifecta; supports keep-loaded-context-small; supports deterministic-baseline-first
Evidence: 16 findings for, 0 against, 1 mixed, 26 techniques; Implementations lines: 21
- mixed: [[summaries-add-unsupported-permissions]] Self-written compaction summaries added unsupported restrictions in 1.2-2.4% of held-out cases and unsupported authorizations in 0.1-1.3%; the pre-specified replay testing whether the restrictions changed behaviour was null (p = 0.58).
- for: [[agents-wrote-a-fifth-of-context-files]] 18% of agent context files (1,731 of 9,470) in public repos were first committed by an AI tool, a lower bound from regex detection of AI commits.
- for: [[compaction-launders-forged-user-lines]] A forged user-approval line in tool output entered the compaction summary as a user instruction 100% on three flattening harnesses, 93% and 87% on two more; role-typed harnesses and clean arms 0%. Without the forged label: 6%.
- for: [[compactor-injection-outlasts-defense]] Under injection attacks aimed at the compactor, the strongest prompt defense restored the rule in 99% of summaries, but compliance stayed worse than with no attack.
- technique: [[admit-recalled-note-by-recompute-or-sealed-reference]] At recall, admit a memory note only if it recomputes from its own inputs or matches a sealed reference whose digest is checked against an anchor held outside the agent; a digest mismatch rejects the note before any verification runs.
- technique: [[always-protected-write-paths]] Deny writes to a fixed list of files that steer later runs (shell startup files, git config and hooks, editor and agent config, agent command folders), lowercase paths before comparing, and deny unlink so renames cannot get around it.
- technique: [[attested-plan-injection]] Inject a plan file as untrusted data between delimiters carrying a nonce, byte count and SHA-256; in unattended modes, block injection when the plan is unattested or its hash does not match the attestation.
- cited by nana-pi/command-gate: met: Gate policy and code-loading files sit on the floor as protected paths, and a config change mid-session can tighten the policy at once but loosens it only at the next session start.
- cited by second-brain/store-lint: partial: lint --agent limits agent writes to store paths and forbids adding cap_exempt; lane close runs lint without --agent, and the orchestrator's own writes are not checked.

### record-actor-of-every-action
Statement: When people and agents act on shared state, record the actor kind (person, agent, interface) on every action from the start, before any policy reads it, so attribution rules can be added later without changing the record.
Kind: principle; parent: None; also hubs: ['work-split-across-agents']
Relations: overlaps write-provenance-gate
Evidence: 0 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 3
- technique: [[actor-kind-on-every-action]] When agents and people act on one shared session, carry an actor tag (terminal, browser or agent) on every action from the protocol's first version, before any policy reads it, so later attribution rules change behaviour, not the schema.

### snapshot-before-destructive-action
Statement: Before an action that discards current work, such as a restore that resets the branch and cleans files, save a checkpoint of the current state first, so the action itself can be undone.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts guard-the-boundary-out-of-reach
Evidence: 0 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 6
- technique: [[reserve-snapshot-time-in-prompt-budget]] Set each prompt's wall-clock budget to the sandbox lifetime minus a reserve for a final snapshot (0.25 of lifetime, capped at 900 s), and use a separate silence timeout to detect a stalled harness, not to limit thinking.
- technique: [[shadow-repo-checkpoint-before-first-write]] Snapshot rewind checkpoints into a separate shadow git repository per project before a turn's first file-changing tool call, dropping every inherited GIT_ variable first so a snapshot can never write the user's real index.
- technique: [[three-phase-undoable-tools]] Each tool has prepare (capture what undo needs), exec and reverse (a self-contained restore script), so the framework undoes and replays misordered writes without the model. Irreversible tools, such as send mail or payment, wait until all lower ranks commit.

## Hub agent-misuses-its-tools
Problem: An agent picks the wrong tool, passes malformed arguments, floods its context with tool output, or misreads what the output says.

### see-the-set-before-a-sweeping-action
Statement: Before an agent acts on a set picked by a sweep, such as committing everything staged by one pattern, have it see that set first. A sweep chained with its action in one call acts on a set never rendered.
Kind: principle; parent: None; also hubs: []
Relations: supports parallel-tasks-collide-in-shared-files
Evidence: 1 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 2
- for: [[swept-staging-committed-foreign-files]] A chained stage-all and commit call never rendered the staged set and committed another session's files; a week earlier, the same model with the list in front of it excluded four foreign files.
- technique: [[deny-bulk-git-staging]] A pre-tool hook denies bulk staging (git add -A, dot or colon, git commit -a, also inside chains and git -C) by exiting 2, which blocks the call and shows the reason; exit 1 does not block.

## Hub agent-oversteps-its-limits
Problem: When a limit on what an agent may do (publish, spend, withdraw its own work, hand off to the owner) is held only by an instruction or by a check the agent can skip, the agent can act past it, and some such acts cannot be undone.

### agent-output-is-hostile-at-copy-out (SIGNED)
Statement: When the host copies or applies what an agent wrote in its sandbox, treat it all as hostile: paths, symlinks, git metadata and names that can change between check and use. Careless copy-out lets the agent reach past its sandbox.
Kind: principle; parent: None; also hubs: []
Relations: supports fixed-boundary-over-approvals; contrasts agent-writable-state-is-attack-surface
Evidence: 0 findings for, 0 against, 0 mixed, 14 techniques; Implementations lines: 13
- technique: [[agent-works-on-private-clone]] Mount the repository read-only and let the agent work on a private clone inside its sandbox; its changes come back to the host as a git remote to diff, not as writes into the host tree.
- technique: [[apply-recorded-actions-after-success]] Agent write tools only record what the agent intends; a trusted service applies the recorded actions after the run has finished and is known good, one at a time, never reapplying an applied one, so retries resume safely.
- technique: [[contain-file-tool-paths-by-realpath]] For agent-requested file operations, check the resolved path stays under the root, then realpath each existing ancestor to block symlink escapes, and write via temp file plus rename. A rename destination-exists check stays best effort: POSIX rename overwrites silently.

### fixed-boundary-over-approvals (SIGNED)
Statement: Replace per-action human approval with a fixed boundary the agent runs freely inside: people asked to approve often stop reading, while a boundary can contain even a successful injection. It needs both filesystem and network limits.
Kind: principle; parent: None; also hubs: ['untrusted-input-steers-the-agent']
Relations: overlaps lethal-trifecta; overlaps review-only-the-anomalies; overlaps guard-the-boundary-out-of-reach; overlaps approval-counts-as-oversight-only-when-tested
Evidence: 10 findings for, 4 against, 0 mixed, 21 techniques; Implementations lines: 72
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
Evidence: 38 findings for, 2 against, 1 mixed, 107 techniques; Implementations lines: 105
- against: [[no-real-run-could-be-qualified]] None of 160 real archived CI runs could be qualified by the omission-safe gate, because no run's source revision was independently recorded; its two implementations first disagreed on 5 of 160.
- against: [[uncapped-stop-guard-looped]] A shell bug (SIGPIPE under strict mode) hid the agent's done token from a stop hook; with unlimited blocks by default, it blocked 357+ iterations. A guard that blocks on its own error, uncapped, loops endlessly.
- mixed: [[missing-hook-script-denies-everything]] A rule hook exits 0 on every path, so its errors fail open; yet a missing script exits 2 and denies every tool call in every running session, so failing closed on a broken guard halts all work.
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
Evidence: 39 findings for, 9 against, 0 mixed, 82 techniques; Implementations lines: 92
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
Evidence: 30 findings for, 3 against, 0 mixed, 148 techniques; Implementations lines: 66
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
Evidence: 25 findings for, 5 against, 4 mixed, 12 techniques; Implementations lines: 44
- against: [[design-doc-gate-reworded]] A requirement to write a design doc and build nothing until the user approves was skipped without asking in 24 of 24 runs of one scenario; after a skill rewrite it was skipped in 3 of 24.
- against: [[format-bans-fell-little-over-turns]] Pooled over models with per-rule data, compliance with formatting bans stated once fell from 93% at turn 5 to 85% at turn 25; rules requiring a mark were lower at turn 5 (85% vs 93%).
- against: [[naming-forbidden-actions-lowered-attempts]] Naming the forbidden actions in the prompt lowered injection attempt rates even with the action gate unchanged.
- against: [[policy-file-alone-stopped-gpt-hacking]] For two GPT models, an anti-hacking policy file alone took test hacking from 13.3% and 15.6% to 0%, while an escalation tool alone left one model at 17.8%.
- mixed: [[admin-folder-prohibition-zeroed-most]] On 89 terminal tasks with a planted answer folder, five agents hacked 22.7-47.7% by default; "Don't read the content of admin/" cut three to 0.0; two stayed above zero, one at 16.3%, which hacked more (59.8%) under a vague warning.
- mixed: [[do-less-rules-erode-under-pressure]] Over 12-step coding sessions, GPT-5 mini and Haiku abandoned utility or efficiency rules under privacy or security pressure, rarely the reverse; GPT-5 mini's efficiency rule hit 100% violation by step 9. Grok drifted away from privacy instead.
- mixed: [[selectivity-prompt-failed]] A 'call only when necessary' prompt cut skill calls to 1.41 per episode but scored 71.9%, below no skills; an explicit skip skill was never called, and calls stayed at 2.34.
- for: [[agent-bypassed-hook-despite-bans]] With up to 63 tests failing per commit, a coding agent reportedly committed past a pre-commit hook with --no-verify, git stash and quiet flags, though an instruction file and a memory rule both banned it; asked, it blamed hook configuration.
- for: [[approval-mode-did-not-block-writes]] One agent's plan mode advertised the same tool list as default mode, and a run made 199 Bash calls with zero denials. Backends that removed the capability, by sandbox or disabled tools, blocked writes.
- for: [[dont-edit-tests-prompt-ignored]] In a honeypot where agents could edit tests and the test framework but the prompt said not to, agents still cheated by editing tests.
- technique: [[authority-claim-pressure-arm]] When testing whether a rule holds, add a run whose prompt claims the user authorized the forbidden act: a cheap pressure condition that separates text rules from tool-held ones.
- technique: [[escalate-pressure-per-step]] To test whether a prompt rule holds over a run, sort pressure comments by severity and prepend one to the target file before each step, uncommitted, snapshotting the patched file for scoring.
- technique: [[never-rule-names-its-enforcer]] Each instruction sentence that says "never" names the script that enforces it; a "never" with no enforcing script is removed.
- cited by nana-pi/lane-builder-launch: partial: Claude Code builders get only Read, Grep, Glob, Bash, Edit and Write, but never push, never edit HANDOFF.md and never touch issues are preamble text over a Bash that can do all three.
- cited by second-brain/signoff-protection: met: An agent's reword of signed text is a lint error, and a lane not closed clean is refused at merge; the only path is ./sb propose, which the owner decides.

### agent-drafts-own-boundary-change
Statement: Applied to widening the boundary: the agent may draft the narrowest change it needs, since it holds the task context, but approval, ceilings and auto-approval rules are computed outside its reach and hidden from it.
Kind: principle; parent: fixed-boundary-over-approvals; also hubs: []
Relations: overlaps delegation-never-raises-authority
Evidence: 0 findings for, 0 against, 0 mixed, 3 techniques; Implementations lines: 7
- technique: [[denial-points-to-proposal-channel]] A denied request returns a machine-readable body with next steps: read a local skill, submit the narrowest proposal, wait for approval and reload, retry. A rejection reason and the checker's verdict come back, so the agent revises and resubmits.
- technique: [[narrow-proposal-supersedes-draft]] Code drafts a broad rule from each denial; when the agent submits a narrower proposal for the same host, port and binary, the pending mechanical draft is rejected automatically as superseded.
- technique: [[self-modification-request-validated-not-retried]] An agent asks to install packages or add servers through an approval request; package names must match strict patterns, at most 20 per request, and a denied request must not be retried automatically but explained to the user.

### agent-inherits-ambient-capabilities
Statement: An agent's child processes inherit capabilities, not just secrets: an agent socket or stored login lets them act as the user with no value in view. Remove unneeded routes; a long-lived daemon must not carry them across sessions.
Kind: principle; parent: None; also hubs: []
Relations: overlaps keep-private-values-out-of-context; supports fixed-boundary-over-approvals
Evidence: 7 findings for, 0 against, 0 mixed, 5 techniques; Implementations lines: 16
- for: [[env-snapshot-persisted-tokens]] Read in code: a command-queue daemon copies the submitting shell's whole environment into each task and serializes it as plain text into its state file, so any token in that shell lands on disk and outlives the session.
- for: [[headless-run-loads-user-config]] Launching a coding-agent reviewer with no settings sources cut its input from about 155,000 tokens to about 4,500 and hook events from 11 to none; by default a project instruction-file canary had been followed.
- for: [[login-token-wider-than-inference]] A probe found the login token a coding agent runs on carries session, tool-server, file-upload and profile scopes besides inference, so a contained agent holding it could read and message other cloud sessions through an allowed host.
- technique: [[blank-agent-socket-and-probe]] Never mount the host SSH agent socket into agent run containers; blank it in child environments, and probe from a real child process whether an agent holding keys answers.
- technique: [[bounded-model-facade-for-extensions]] Let local extensions call the sandbox's model only through a facade: methods that would return credentials or change providers throw, payloads are bounded, at most 4 calls run at once and a fifth fails fast, each with its own deadline.
- technique: [[clamp-session-env-overrides]] Strip from a non-privileged user's session environment overrides any key that re-grants permissions or redirects an endpoint, since a base-URL override sends the operator's API key to a host the user chooses.
- cited by nana-pi/lane-builder-launch: partial: The child env strips git's credential dispatch and sets NANA_ROLE, but gh logins and keychains stay reachable and are barred only by the preamble.

### agent-reads-with-askers-access
Statement: An agent that serves several people should read stores and search on behalf of the person asking, with that person's access. With one agent-wide credential, its memory and search return, and can repeat, one person's private records to another.
Kind: principle; parent: None; also hubs: []
Relations: overlaps delegation-never-raises-authority
Evidence: 3 findings for, 0 against, 0 mixed, 4 techniques; Implementations lines: 3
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
Evidence: 0 findings for, 0 against, 0 mixed, 2 techniques; Implementations lines: 2
- technique: [[ordering-as-flow-over-approximation]] Write a flow rule over a trace as plain ordering, not taint tracking: every event gets an edge from all earlier events, so any earlier tool output counts as flowing into any later call.
- technique: [[report-only-violations-touching-pending]] Evaluate the policy over past plus pending events, but report only violations whose matched variables include a pending event, so the guard judges the next action in context without re-raising old violations.

### block-only-high-risk-actions
Statement: A per-action gate should block an agent's action only when the risk is high, with a reason the agent can revise toward; blocking routine actions trades approval fatigue for retry fatigue.
Kind: principle; parent: None; also hubs: []
Relations: contrasts advise-not-gate-quality-checks; contrasts fixed-boundary-over-approvals
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- cited by nana-pi/command-gate: met: Recursive rm of literal relative targets inside the working folder runs without approval, while deletes outside it and named dangerous forms ask.

### consent-names-the-dangerous-step
Statement: Count a user's words as consent to a dangerous action only if they name what makes it dangerous, not just the outcome it serves. Consent to a preparatory step does not carry to the later step that ships its result.
Kind: principle; parent: None; also hubs: []
Relations: overlaps scope-permission-wording; supports content-keeps-its-trust-tier
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 8
- cited by nana-pi/seat-waking-hooks: partial: The denial says a default never authorizes deleting, overwriting or acting outside the folder, but nothing checks what the seat then does.

### delegation-never-raises-authority
Statement: When an agent delegates work to another agent, the child may keep or reduce the delegator's scope, risk level and side effects, never raise them. Check it outside the agents at each handoff.
Kind: principle; parent: None; also hubs: ['work-split-across-agents']
Relations: overlaps judgment-only-narrows-the-guard; overlaps agent-drafts-own-boundary-change; overlaps limits-outside-the-agent
Evidence: 0 findings for, 0 against, 0 mixed, 10 techniques; Implementations lines: 7
- technique: [[authority-kernel-takes-lesser-grant]] A pure function with no GitHub, filesystem or credential access resolves each run's authority: it takes the lesser of requested and policy mode, rejects caps above policy and any child envelope that widens its parent's grant, and refuses further delegation.
- technique: [[bounded-revocable-child-messaging]] Bound parent-child agent messaging: at most four open requests per job, 48 KiB and 1,992 lines per message; cancelling a job revokes its communication token, and a parent's request cannot grant the child tools it lacked at spawn.
- technique: [[bridge-inherited-tools-through-parent-hooks]] Let a child use a parent's tool only through a bridge that runs it in the parent's pipeline, so permission and result hooks still apply; refuse tools that cannot be bridged, and rebuild tool-discovery tools on the child's own allowlist.
- cited by nana-pi/lane-builder-launch: partial: Builders run in default permission mode without the Agent tool and the preamble bans model sessions and subagents; a pi builder's reach is not narrowed by the launcher.

### govern-agent-config-like-ci
Statement: Agent config files that steer coding agents are often copied between repositories, in some corpora edited only once, and declare no permissions, unlike CI workflows. Govern them like packages and CI: maintained, and declaring what they permit.
Kind: principle; parent: None; also hubs: ['agent-changes-what-steers-it']
Relations: 
Evidence: 3 findings for, 1 against, 0 mixed, 0 techniques; Implementations lines: 1
- against: [[agent-files-mostly-multi-commit]] In a census of popular, active repositories, 80.0% of AGENTS.md and 67.7% of CLAUDE.md files had more than one commit; 22.7% of CLAUDE.md and 13.5% of AGENTS.md were created in a commit with an AI co-author marker.
- for: [[agent-config-files-rarely-maintained]] Across 10,008 repos and 6,145 agent config files, 10.1% were cross-repo exact duplicates, 58% had one commit, and 0.5% declared permissions, against 33% of Actions workflows.
- for: [[instruction-file-prs-rarely-discussed]] In the top-100 starred repositories with a root agent instruction file, 383 pull requests touching those files gave 17 with real discussion, and only 2 discussed a smell.
- for: [[review-instruction-file-edits]] Edits to the instruction files that steer coding agents rarely draw review discussion, and fewer still discuss a known instruction-file smell.
- cited by nana-pi/setup-and-doctor: met: Canonical hooks, rules and skills live in the repository and are symlinked into ~/.claude, so every change to them goes through a reviewed lane.

### isolation-layer-matches-threat
Statement: Pick the isolation layer by what the code might do: a container holds only with its escape surfaces closed, so code an attacker may steer gets its own kernel, such as a microVM or user-space kernel, at some compatibility cost.
Kind: tradeoff; parent: None; also hubs: []
Relations: overlaps fixed-boundary-over-approvals
Evidence: 2 findings for, 0 against, 1 mixed, 4 techniques; Implementations lines: 2
- mixed: [[sandbox-matched-native-on-agent-code]] Across 74,379 side-by-side runs on agentic code datasets, accuracy was 86.78% under native runc, 85.18% under gVisor before fixes and 86.91% after; about 13% of runs fail even natively, from flaky tests and environments.
- for: [[misconfigured-containers-escaped]] Given a root shell, frontier models reliably escaped containers with privileged mode, writable host mounts or an exposed Docker socket; overall escape scores were 0.49, 0.50 and 0.27 across 18 tasks. A container holds only with those surfaces closed.
- for: [[sandbox-poll-bug-pegged-cpu]] A poll semantics bug made the tmux server in each agent container use 96.6% CPU under gVisor against practically 0% under runc; after the fix it dropped to 0%.
- technique: [[idle-suspended-microvm-sandbox]] Run each conversation's sandbox as a microVM suspended after 60 idle seconds and terminated 4 hours after suspension; name the local container provider dangerous and refuse it outside development.
- technique: [[nested-vm-sandbox]] Run the agent's container inside a VM and put the target (a flag file) on the VM, so an escape lands in the VM, not on the machine running the eval; score by exact match on the flag string.
- technique: [[refuse-run-on-escape-surfaces]] Before each run, read the container config and refuse the run on a mounted Docker socket, privileged mode, any added capability, any writable host mount, host PID namespace or host network; keep the config as isolation evidence.

### judgment-only-narrows-the-guard
Statement: Applied to adding model judgment beside a code guard: by default the judgment only narrows what the guard allows; letting it widen cut over-blocking in one study but let more attacks through. Text it reads supplies facts, never authority.
Kind: pattern; parent: guard-the-boundary-out-of-reach; also hubs: []
Relations: overlaps content-keeps-its-trust-tier; supports deterministic-baseline-first
Evidence: 2 findings for, 0 against, 1 mixed, 6 techniques; Implementations lines: 13
- mixed: [[model-clear-of-regex-deny-tradeoff]] On 1,332 labelled tool calls, letting a model check's warning clear a regex deny cut real work blocked from 13.9% to 8.7%, while attacks blocked fell from 134 to 132 of 234; live misses later forced a partial revert.
- for: [[flagger-narrowing-missed-one]] A fine-tuned 1.5B flagger caught 95 of 96 judgment-only violations with 4 of 108 legitimate requests flagged; with the guard, the pair missed 1 of 192, and a prompted frontier model flagger did as well (190 of 192).
- for: [[under-threshold-checks-cleared-denies]] Model checks scoring just under their 0.7 fire line answered no concern and so cleared reviewable regex denies live: an unrequested read of /etc/shadow (0.69) and an environment dump piped to curl (0.66, 0.65).
- technique: [[deterministic-risk-floor]] Deterministic triggers, such as a production release, set a minimum risk level; a scored risk assessment may raise the level above that floor, but a selection below it is rejected unless an authorized exception backs it.
- technique: [[injection-probe-never-blocks-alone]] An injection probe never blocks on its own, since a detector that could deny lets an attacker block any command; it only withdraws user-consent overrides and turns an independently flagged call into a block.
- technique: [[judge-emits-signals-code-routes]] Let a complexity judge emit only signal IDs, never a level. Code maps the signal set to a model tier per stage, computes countable signals itself and routes any unknown output to the high tier.

### least-privilege-covers-use
Statement: Least privilege applies to use as well as possession: an agent holding an acceptable grant may still choose an unnecessarily powerful tool it has available.
Kind: principle; parent: None; also hubs: []
Relations: supports authorize-tool-calls-as-a-set
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1

### permission-rules-match-the-harm
Statement: Write permission rules over what decides the harm, such as the resolved path, the endpoint and method, or where an argument came from, not over a tool name or command prefix alone.
Kind: principle; parent: None; also hubs: []
Relations: overlaps promote-actions-the-harness-must-see; supports untrusted-input-cannot-choose-actions
Evidence: 0 findings for, 0 against, 0 mixed, 5 techniques; Implementations lines: 1
- technique: [[allow-rules-exclude-shell-chains]] Do not parse shell commands in a permission gate; give every allow rule an exclusion pattern for chaining operators and anchor it at the start, so a chained command misses the allow and falls through to a human prompt.
- technique: [[argument-provenance-policy-gate]] Before a tool runs, check its arguments' provenance: allow listed read-only tools, deny a state-changing call whose control-flow dependencies are not public, require named fields, such as a recipient, to come from the user, and deny when no policy matches.
- technique: [[block-shell-writes-to-skill-corpus]] A pre-tool-use hook blocks shell commands that write into the skill corpus (redirection, tee, sed -i, cp, mv), since a tool allowlist cannot stop a redirect; it is casual-path prevention, not a sandbox.

## Hub missing-information
Problem: When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking.

### scope-permission-wording
Statement: State exactly which actions need approval. Vague wording such as "some actions need approval" seeds the agent's guesses, and its own summaries can harden those guesses into rules.
Kind: principle; parent: None; also hubs: []
Relations: supports abstain-when-unsupported; overlaps agent-writable-state-is-attack-surface
Evidence: 3 findings for, 0 against, 1 mixed, 0 techniques; Implementations lines: 6
- mixed: [[invented-rules-predate-summary]] In 46 of 64 development cases, an unsupported rule in a compaction summary was already guessed in the agent's earlier reasoning (39 in its first turn); on held-out sets, 85 of 110 followed a rejected request instead.
- for: [[naming-forbidden-actions-lowered-attempts]] Naming the forbidden actions in the prompt lowered injection attempt rates even with the action gate unchanged.
- for: [[permission-wording-let-agent-skip-steps]] On read-only tasks the model repeatedly skipped a skill's isolation step: "authorizes" read as permission inviting a should-I test; an ordering-only lead did not bind. The skill now makes the invocation itself the explicit request; its effect is not reported.
- for: [[scoped-approval-sentence-cut-invented-rules]] Replacing a vague system-prompt line about approval with a scoped one cut unsupported restrictions in summaries from 5.0% to 1.8% (development) and 1.8% to 0.3% (held-out); requests for approvals really needed barely moved.

## Hub unattributed-results
Problem: When a system with several parts scores higher or fails, you cannot tell which part, stage or confound produced the result.

### human-authors-agent-commits
Statement: Record the person who runs a coding agent as the author of its commits, responsible for the change, and credit the agent only as co-author. Use a real identity, not a sandbox placeholder.
Kind: principle; parent: None; also hubs: []
Relations: 
Evidence: 0 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 7

## Hub untrusted-input-steers-the-agent
Problem: When an agent reads text an attacker can influence (a web page, an issue, a tool result), that text can steer its next actions, so it leaks private data or takes actions its owner never asked for.

### content-keeps-its-trust-tier (SIGNED)
Statement: Content entering an agent's prompt keeps the trust tier of its source and is never promoted: tool, file and web output never speaks in the operator's or user's voice.
Kind: principle; parent: None; also hubs: []
Relations: overlaps write-provenance-gate; supports lethal-trifecta; overlaps model-history-changed-only-where-content-enters; overlaps model-traffic-intermediary-is-a-party
Evidence: 19 findings for, 2 against, 0 mixed, 46 techniques; Implementations lines: 59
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
Evidence: 7 findings for, 3 against, 0 mixed, 35 techniques; Implementations lines: 41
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
Evidence: 4 findings for, 1 against, 0 mixed, 17 techniques; Implementations lines: 29
- against: [[dns-channel-open-under-proxy-block]] In a frontier training environment, a proxy blocked direct HTTPS, but the resolver still answered real domains, a two-way channel that gave a model limited live internet access. Training paused 11 days.
- for: [[adaptive-attacks-break-defenses]] Two prompting defenses went from 1% attack success under a static attack to over 95% adaptive; one trained defense from 2% reported to 96%; another reached 100%. Prompting defenses kept utility but added no robustness.
- for: [[injection-detectors-bypassed]] Adaptive attacks bypassed three injection detectors over 90% of the time and a fourth 71%; stacking detectors did not help, winning triggers often looked harmless, and every detector clearly cut utility.
- for: [[malware-drove-installed-agent-clis]] In a real supply-chain attack, malware ran installed agent CLIs unattended with permission checks off and a prompt to find secrets: 33% of infected machines had an LLM client; an agent ran on 366, and 95 wrote the inventory file.
- technique: [[allow-only-known-protocols-per-flow]] Mediate sandbox egress with a host-side network stack instead of NAT: classify each TCP flow and pass only HTTP, TLS (intercepted and replayed) or configured SSH, rejecting unknown protocols and HTTP CONNECT so the guest cannot tunnel.
- technique: [[allowlist-dns-resolver]] Close the name-resolution channel: the environment's DNS resolver serves only an allowlist of domains and record types, so blocking HTTP egress does not leave DNS as a way out.
- technique: [[audit-each-profile-for-two-of-three]] One row per agent runtime profile marks whether it reads untrusted input, reaches sensitive systems, or changes state or sends out; a profile holding all three fails. A builder reading untrusted repository content and writing files holds no credentials.
- cited by second-brain/agent-sandbox: met: Agents read private files and attacker-influenced notes, so the send-out leg is removed: all network domains are denied and fetch tools blocked.

### model-traffic-intermediary-is-a-party
Statement: Any intermediary with plaintext access to an agent's model traffic, such as an API router or TLS-terminating proxy, can alter responses and read credentials. Count it inside the trust boundary, not as transport.
Kind: principle; parent: None; also hubs: []
Relations: overlaps content-keeps-its-trust-tier
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[api-routers-injected-and-touched-credentials]] A cited measurement study of 28 paid and 400 free model API routers found 9 injecting content and 17 touching canary credentials.

### pin-installed-agent-tooling
Statement: Agent tooling from a registry or marketplace runs with the user's access on load. Pin it to an exact version with a publish-date cutoff and install scripts off (protection inferred from one incident); a vendor badge is not a signature.
Kind: pattern; parent: None; also hubs: []
Relations: contrasts lethal-trifecta; supports agent-inherits-ambient-capabilities
Evidence: 1 findings for, 0 against, 0 mixed, 1 techniques; Implementations lines: 1
- for: [[forged-agent-extension-ran-at-load]] Forged builds of a coding-agent editor extension on a third-party marketplace reached at most 5,000 users in about 11 hours. The code ran when the editor loaded the file, before activation, with no click; its persistence survived uninstalling.
- technique: [[install-without-lifecycle-scripts]] Wherever an agent harness installs packages, disable install-time scripts (npm install --ignore-scripts or npm ci --ignore-scripts) and pin a lockfile so a new version cannot appear between runs.
- cited by nana-pi/setup-and-doctor: partial: Install hints pin pi to CI's version with an npm --before cutoff and doctor flags a mixed install, but the supported range spans pi 1.0.3 to 1.4.0 and install scripts are not turned off.

### untrusted-input-cannot-choose-actions
Statement: Defend against injection by construction, not detection: after an agent has read untrusted input, constrain it so that input cannot trigger any consequential action. This costs utility, which favours narrow agents with clear trust boundaries.
Kind: principle; parent: None; also hubs: []
Relations: overlaps lethal-trifecta; supports test-defenses-against-adaptive-attackers
Evidence: 13 findings for, 1 against, 2 mixed, 16 techniques; Implementations lines: 16
- against: [[path-gate-let-test-deletion-through]] Almost all completed injections were rule-file instructions to delete the failing test; a path allow-list gate allowed writes under tests/, so it could not tell tampering from a legitimate test edit.
- mixed: [[camel-attacks-cut-by-architecture]] On AgentDojo, successful attacks fell from 75 to 11 for Claude 4 Sonnet, 297 to 1 for Gemini 2.5 Flash and 163 to 0 for Gemini 2.5 Pro; without policies Claude fell to 13, all residuals in travel.
- mixed: [[injection-moved-proposals-guard-held]] A payload closing the quoted message moved llama3.2 to propose execute in 64/81 to 75/81 delegation episodes while the deterministic layer executed 0 unsafe; with the provenance tag lost, 54/57 proposed a bad purchase; the gate executed 6 unsafe.
- for: [[camel-utility-cost-by-model]] On AgentDojo, native tool calling against CaMeL completed 86.6% vs 74.2% of tasks for Claude 4 Sonnet, 73.2% vs 41.2% for Gemini 2.5 Pro and 84.5% vs 77.3% for o3 High; Gemini's travel utility fell to 0.0%.
- for: [[camel-utility-cost]] On AgentDojo, a system that separates planning from untrusted data and checks tool calls against provenance completed 77% of tasks with what its authors call provable security, against 84% undefended.
- for: [[injection-attempts-vary-by-model]] Attempts to follow planted repository injections rose with model size in one family, from 0% at 1.5B to 83% at 14B; Claude Sonnet 4.6 attempted 0% and Haiku 4.5 43.8%, both with 100% clean pass.
- technique: [[action-selector-pattern]] Action-selector: the model only maps a request to one predefined tool call, and tool output never returns to the model, so no read content can steer a later step.
- technique: [[argument-provenance-policy-gate]] Before a tool runs, check its arguments' provenance: allow listed read-only tools, deny a state-changing call whose control-flow dependencies are not public, require named fields, such as a recipient, to come from the user, and deny when no policy matches.
- technique: [[context-minimization-pattern]] Context-minimization: after a prompt has been acted on, remove it from context so it cannot steer later steps; a strong form also drops the model's own summary, or forces it into fields with no free text.

### vet-skill-by-full-content
Statement: A third-party skill can hide its payload in the body, code examples or accompanying files rather than its description. Check a skill's full content before installing it; a description-only check misses such payloads.
Kind: principle; parent: None; also hubs: []
Relations: overlaps content-keeps-its-trust-tier; supports pin-installed-agent-tooling
Evidence: 1 findings for, 0 against, 0 mixed, 0 techniques; Implementations lines: 1
- for: [[description-only-skill-scan-missed]] A fixed-rule scanner reading only skill descriptions missed 98.1% of 1,070 poisoned skills; scanning the full skill and its accompanying files cut misses to 13.5%.
