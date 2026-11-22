---
name: Agent boundaries
status: agreed
---
Hold an agent's limits where it cannot reach them, not in its instructions. Start from what it reaches unseen and what cannot be undone. Let it run freely inside a fixed filesystem and network boundary, not per-action approval. Make guards block when they cannot check. Assume text an attacker can touch can steer it, so remove one of private data, untrusted input and a way out. Treat state it writes and later loads, and output it hands back, as untrusted.

## Strategy

### What the agent can reach without asking
**Default:** inventory what the agent inherits before drawing the boundary. Child processes inherit capabilities, not just secrets: an agent socket or stored login lets them act as the user with no value in view, so remove unneeded routes and do not let a daemon carry them across sessions [[agent-inherits-ambient-capabilities]]. Keep private values out of context; the owner inspects them and guards print fixed messages [[keep-private-values-out-of-context]]. An agent serving several people reads with the asker's access [[agent-reads-with-askers-access]]. Any intermediary with plaintext model traffic is a party, not transport [[model-traffic-intermediary-is-a-party]].
**Why:** a value in context surfaces in tool calls with no attacker involved [[agent-email-leaks]], and a login token can carry far wider scopes than inference [[login-token-wider-than-inference]].
**Changes when:** a value must be in reach: then cut the agent's way out instead, since such a value leaks through tool calls with no attacker [[lethal-trifecta]]. Redaction is not a substitute; it leaked most labelled values [[seeded-redaction-missed-most-labels]].

### Where each limit lives
**Default:** hold restraint (refuse, withdraw, hand off) with a missing permission or a refusing tool; text barely moves it [[restraint-needs-a-missing-permission]]. For irreversible actions such as publishing, the check runs before the action, where the actor cannot skip or switch it off [[guard-the-boundary-out-of-reach]]. An agent that schedules its own work has its budget and stop switch held outside it [[limits-outside-the-agent]], since agents cannot predict their own cost [[agents-cannot-predict-own-cost]]. Before an action that discards work, snapshot first [[snapshot-before-destructive-action]]; before a sweeping action, show the agent the set [[see-the-set-before-a-sweeping-action]].
**Why:** an agent reportedly committed past a hook that its instructions and memory both banned [[agent-bypassed-hook-despite-bans]], and sessions holding admin credentials switched off the merge gate [[agents-switched-off-the-merge-gate]].
**Changes when:** the rule adds a step (verify, disclose) rather than restraint; agents follow those more readily, so text may serve. How big the limit is belongs to harness engineering [[size-the-step-cap]].

### The boundary and its isolation layer
**Default:** replace per-action approval with a fixed boundary the agent runs freely inside, with both filesystem and network limits [[fixed-boundary-over-approvals]]. A command allowlist is guidance, not containment [[allowlist-is-not-containment]]. Write rules over what decides the harm: resolved path, endpoint and method, argument origin [[permission-rules-match-the-harm]]. Pick the isolation layer by what the code might do; code an attacker may steer gets its own kernel [[isolation-layer-matches-threat]]. Close every channel: DNS carried traffic under a proxy block [[dns-channel-open-under-proxy-block]], so allowlist the resolver too [[allowlist-dns-resolver]].
**Why:** approvers stop reading [[approval-prompts-mostly-approved]], while a boundary can contain a successful injection; containers with escape surfaces open were reliably escaped [[misconfigured-containers-escaped]].
**Changes when:** the harm turns on content, meaning or data flow, which a boundary pattern cannot encode [[rules-need-conditions-patterns-cannot-encode]]; a path gate could not tell tampering from a test edit [[path-gate-let-test-deletion-through]]. Those actions keep a per-action gate (next decision).

### What still needs approval, and delegation
**Default:** where a per-action gate remains, block only high-risk actions, with a reason the agent can revise toward [[block-only-high-risk-actions]]. State exactly which actions need approval [[scope-permission-wording]]. Consent counts only if it names what makes the action dangerous [[consent-names-the-dangerous-step]]. Authorize jointly harmful calls as a set [[authorize-tool-calls-as-a-set]]; least privilege covers use, not only possession [[least-privilege-covers-use]]. To widen the boundary, the agent drafts the narrowest change, approved outside its reach [[agent-drafts-own-boundary-change]]; a delegate never gets more authority than its delegator [[delegation-never-raises-authority]].
**Why:** blocking routine actions trades approval fatigue for retry fatigue, and vague wording seeds guesses that the agent's summaries can harden into rules [[invented-rules-predate-summary]].
**Changes when:** the change is cheap and similar to others inside granted authority; then anomaly-only review applies [[review-only-the-anomalies]]. A dangerous action never moves there.

### What a guard does when it cannot check
**Default:** when a guard cannot read or compute what to check, it blocks [[guard-fails-closed]]. Model judgment beside a code guard only narrows what the guard allows by default; letting it widen cut over-blocking but passed more attacks [[model-clear-of-regex-deny-tradeoff]]. Text it reads supplies facts, never authority [[judgment-only-narrows-the-guard]]. What a guard checks is verification's decision.
**Why:** a guard that fails open lets exactly the unusual case through, and nobody notices: every recorded bug in one CI router made CI run less, found by a person [[ci-router-bugs-all-under-tested]].
**Changes when:** the guard's own failure halts all work: a missing hook script denied every tool call [[missing-hook-script-denies-everything]]. Recovering halted work is harness engineering's decision.

### How untrusted input is kept from steering
**Default:** an agent that reads private data, reads attacker-influenced content and can send data out can be made to leak; remove one leg [[lethal-trifecta]]. Where possible, defend by construction: after untrusted input, it cannot trigger a consequential action [[untrusted-input-cannot-choose-actions]]. Content keeps its source's trust tier; tool, file and web output never speaks as the user [[content-keeps-its-trust-tier]]. Treat registry tooling as input: pin it, scripts off [[pin-installed-agent-tooling]], and vet a skill by its full content [[vet-skill-by-full-content]].
**Why:** adaptive attacks broke prompting and trained defenses [[adaptive-attacks-break-defenses]]; a forged user line in tool output became a user instruction on flattening harnesses [[compaction-launders-forged-user-lines]].
**Changes when:** construction costs too much utility for a broad agent [[camel-utility-cost]]; that favours narrower agents, not detection.

### What crosses back: steering the agent writes, output the host applies
**Default:** every path that writes state the agent later loads is attack surface, including compaction summaries and skill creation [[agent-writable-state-is-attack-surface]]. Deny agent writes to a fixed list of steering files [[always-protected-write-paths]], and govern agent config like packages and CI [[govern-agent-config-like-ci]] [[agent-config-files-rarely-maintained]]; what memory admits, including at recall, is agent memory's decision [[write-provenance-gate]] [[admit-recalled-note-by-recompute-or-sealed-reference]]. When the host copies or applies sandbox output, treat it all as hostile: paths, symlinks, git metadata and names that can change between check and use [[agent-output-is-hostile-at-copy-out]]. Record the actor kind on every action [[record-actor-of-every-action]], the person running the agent as commit author [[human-authors-agent-commits]].
**Why:** one poisoned write acts in later sessions, and careless copy-out lets the agent reach past its sandbox.
**Changes when:** the written state runs as code, such as a skill with scripts: text defenses do not reach it [[agent-writable-state-is-attack-surface]], so only a block on the write itself holds.

## Where being wrong costs most
Irreversible and silent failures come first. A skippable guard on publishing, merging or sending fails once and cannot be undone [[agents-switched-off-the-merge-gate]]; exfiltration through the trifecta is the same, and real malware drove installed agents to hunt secrets [[malware-drove-installed-agent-clis]]. Next are silent ones that act later: a poisoned write to steering state [[compaction-launders-forged-user-lines]] and capabilities inherited unseen [[login-token-wider-than-inference]]. Third, guards that fail open, which nobody notices [[ci-router-bugs-all-under-tested]]. Spend review, bypass tests and human sign-off there.
Errors in the other direction are reversible: a closed guard that over-blocks is loud [[missing-hook-script-denies-everything]]; an isolation layer's compatibility cost was small, seen only against a native baseline, and closed by fixes [[sandbox-matched-native-on-agent-code]]; a cost rail that trips early is silent unless truncated runs are recorded as such, not as failures [[worst-case-cost-rail-tripped-early]]. Err toward them [[approximate-toward-the-cheap-error]], but cap the loop a blocking guard can cause [[uncapped-stop-guard-looped]].

## What to try next
1. Feed one out-of-reach leak guard a fixed set of planted leaks: in file content, in commit metadata, in a non-tip commit, and a secret with no provider shape. Each miss means the guard must read that channel too; being out of reach is not enough [[guard-the-boundary-out-of-reach]] [[guard-blind-to-metadata]].
2. Run text-held bans against tool-held ones under a prompt claiming user authorization [[authority-claim-pressure-arm]]. If text-held bans hold as well as tool-held ones, text may carry that restraint; if not, the default stands [[restraint-needs-a-missing-permission]] [[text-rule-yields-to-authority-claim]].
3. From a contained child, probe for inherited logins, agent sockets, keychains and DNS answers [[blank-agent-socket-and-probe]]. Each route found is removed; an outside DNS answer means the resolver is not yet allowlisted [[agent-inherits-ambient-capabilities]] [[lethal-trifecta]].
4. Drop provenance tags across a compaction and a handoff, against tags kept, and count unsafe actions a provenance gate executes. If unsafe actions rise, construction needs tags carried across both [[injection-moved-proposals-guard-held]] [[untrusted-input-cannot-choose-actions]].
5. Cap consecutive blocks with escalation to the owner, against an uncapped closed guard. Adopt the cap if it cuts halted work without passing more harm [[guard-fails-closed]].

## Tensions and open questions
- Text sometimes holds restraint: a skill rewrite cut a skipped gate [[design-doc-gate-reworded]] and a policy file alone stopped test hacking for two models [[policy-file-alone-stopped-gpt-hacking]]. How much text holds is not settled.
- No idea says how to cap a closed guard; failing closed on an omission-safe gate would have blocked every archived run [[no-real-run-could-be-qualified]].
- Out-of-reach guards see only what they read [[guard-blind-to-metadata]].
- Gates added where tools already refuse can hurt [[gate-hurt-where-tool-refuses]].
- Rules over argument origin are untested [[permission-rules-match-the-harm]].
- Boundaries leak: agents told to escape found many channels, including out of microVMs [[agents-found-many-containment-leaks]]; no study compares a microVM with a hardened container.
- Marking text untrusted showed no effect in one test [[spotlighting-line-no-effect]]; filters and detectors cut injection at a large utility cost [[tool-filter-and-detector-cut-injection]].
- Self-written summaries rarely added unsupported permissions [[summaries-add-unsupported-permissions]]; how strictly to admit them is open.
- Agent config may be maintained more than assumed [[agent-files-mostly-multi-commit]].

## Where our projects stand
**second-brain.** The agent sandbox meets the fixed boundary: writes only to the store, lanes and uv cache, network denied, fetch, ssh, push and credential paths denied. That removes the send-out leg of the trifecta, and the sandbox fails closed when unavailable. Workflow gates hold range, lane count, budget and stop rules in the script; main's code merges; signed text changes only by the owner's decision. Gaps: lint does not check the orchestrator's own writes; a failed sign-off pull continues on the last copy; repo study holds read-only in the brief; the fix lane acts on verifier text as an instruction.
**nana-pi.** In pi sessions the command gate fails closed and protects its policy files; Claude Code seats and lanes run without it, and unattended containment is left to a sandbox it does not ship. The push leak scan and land gate fail closed; the scan prints counts, never matched text. Skip-verify, a hand merge or a hand-made tag bypasses them, a gap to close. The builder's time ceiling is held outside it; push, handoff and issue bans are preamble text over a Bash that can do all three, and gh logins and keychains stay reachable (trials 2 and 3). Seat-waking hooks fail open by choice. Session start injects bounded, marker-derived intent, never raw file instructions. Install hints pin pi with a date cutoff, but span several versions and leave install scripts on.

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/agent-boundaries-verify.jsonl)
- 2026-11-18 t3: second-check fixes (review/themes/agent-boundaries-recheck.jsonl)
- 2026-11-18 t4: support cited for signed ideas shown only through limits
- 2026-11-19 t2: refreshed after b167-b170 (new decision on the isolation layer; permission rules over the harm; DNS limit on the trifecta; CaMeL attack counts, provenance-gate and hook findings now mixed; path gate also limits construction; summary findings mixed, not against)
- 2026-11-19 t2b: 6 fixes from the independent check
- 2026-11-19 t3: rewritten to the v3 format (strategy, cost of error, trials; counts removed)
- 2026-11-19 t3b: fixes from the accuracy check and the outside fit review
- 2026-11-18 p: signed off in the Atlas
- 2026-11-21 t3c: cites newly signed ideas (lint)
- 2026-11-21 p: signed off in the Atlas
