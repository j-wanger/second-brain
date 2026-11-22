---
name: Agent processes inherit capabilities, not only secrets
aliases: [ambient authority, inherited agent socket, capability leak]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: keep-private-values-out-of-context, type: overlaps, why: "shared: private access reaching what an agent's tools do, with no attacker; differs: here no value is ever visible, so scrubbing by value or name misses it"}
  - {to: fixed-boundary-over-approvals, type: supports, why: "a boundary must cover inherited sockets and logins, not only files and network"}
---
An agent's child processes inherit capabilities, not just secrets: an agent socket or stored login lets them act as the user with no value in view. Remove unneeded routes; a long-lived daemon must not carry them across sessions.

## Implementations
- notes/items/news-ycombinator-com-item-id-50422628.md: the agent's child-environment scrub drops names matching KEY, SECRET or TOKEN; the agent socket variable matches none (the case to avoid)
- notes/items/gh-apple-container.md: a persistent dev VM mode mounts the whole home folder read-write, forwards the ssh-agent and grants passwordless sudo, putting every repo and credential in an agent's reach (the case to avoid)
- sources/repos/cyrusagents__cyrus.md: the changelog says subprocess credentials are scrubbed, but the session code overlays the full parent environment with the scrub flag off (the case to avoid, unmeasured)
- notes/items/gh-earendil-works-gondolin.md: the agent loop and its model API key stay on the host while read, write, edit and bash run in a VM; the host env is not forwarded, and paths escaping the workspace throw
- notes/items/gh-nolabs-ai-nono.md: the default policy denies the agent ~/.ssh, ~/.aws, keychains and browser data
- notes/items/gh-betterleaks-betterleaks.md: two environment variables silently switch on live validation, which sends found secrets to provider APIs; a wrapper should clear them (inferred)
- notes/items/simonwillison-net-2026-jan-6-a-field-guide-to-sandboxes-for-ai.md: withhold credentials, network and host mounts rather than grant and clean up after (forum comment, unmeasured)
- sources/repos/HarminChee__WitnessGym.md: WitnessGym starts the agent with a minimal environment plus an allowlist of variable names, a timeout, a 10 MiB output cap and a process-group kill (unmeasured)
- +8 more like these: notes/items/news-ycombinator-com-item-id-50422628.md; sources/repos/KKKKhazix__agent-autoloop.md; sources/repos/MarioMagdy__foreman.md; sources/repos/OrchestratorInc__agent-orchestrator.md; sources/repos/agentclientprotocol__agent-client-protocol.md; sources/repos/omnara-ai__omnara.md; sources/repos/smol-machines__smolvm.md
- notes/items/news-ycombinator-com-item-id-50422628.md: a coding agent's long-lived remote daemon kept the SSH agent socket of whichever session started it, so later tool commands, across sessions, signed with the user's keys
- notes/items/news-ycombinator-com-item-id-50422628.md: where agents need no network credentials, removing the route is simpler than a credential broker, which here was about 1,000 lines and still skipped SSH agents (the note's judgement, unmeasured)
- sources/repos/KKKKhazix__agent-autoloop.md: the agent's whole interface to its hub is its final message plus an optional receipt block, so it needs no tool, key or connection to the hub (unmeasured)
- sources/repos/MarioMagdy__foreman.md: worker worktree preparation lists env names matching KEY, TOKEN, SECRET, PASSWORD, DSN and similar to blank, since workers inherit the parent shell; a name filter, so a socket variable passes (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: a reviewer process runs from a private root with HOME, XDG and TMP redirected, never the checkout as working directory, authorized by a content-addressed manifest of exact runs; called not a sandbox (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: client tools run over the agent connection already authorized, since a separate listener or subprocess adds a communication path and makes isolation harder (unmeasured)
- sources/repos/omnara-ai__omnara.md: a subagent's config is copied from its parent with Git credentials, integration tools and interaction handlers removed, and spawning removed at the depth limit (unmeasured)
- sources/repos/smol-machines__smolvm.md: the VM is only the boundary; every folder mounted, port opened, host allowed, and secret or SSH agent forwarded becomes something the workload can use, so give it only what it needs (unmeasured)

## History
- 2026-11-16 b48: created from the HN thread on a desktop agent forwarding the SSH agent; no idea covered capabilities inherited with no visible value
- 2026-11-16 f-b48: HN 50422628 removal-over-broker line hedged (verifier b48, log 7135): 'where agents need no network credentials'; statement unchanged
- 2026-11-16 b63: refined with apple/container; statement unchanged
- 2026-11-16 b63: refined with Gondolin; statement unchanged
- 2026-11-16 b63: refined with nono; statement unchanged
- 2026-11-16 b64: refined with the Betterleaks code study; statement unchanged
- 2026-11-17 b78: refined with Willison's sandbox field guide post; statement unchanged
- 2026-11-17 b94: refined with the WitnessGym repo note; statement unchanged
- 2026-11-17 b97: refined with agent-autoloop; statement unchanged
- 2026-11-17 b99: refined with the foreman repo study; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator reviewer gateway; statement unchanged
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
- 2026-11-17 b122: refined with the Gondolin repo note; statement unchanged
- 2026-11-17 f-b121: Cyrus env-scrub line moved here from keep-private-values-out-of-context (verifier b121, log 16851), marked the case to avoid; statement unchanged
- 2026-11-17 f-b122: verifier b122 (log 16984): Gondolin repo line removed; the idea already holds Gondolin's tools-in-VM extension from the earlier note; statement unchanged
- 2026-11-18 b145: refined with the Omnara repo study; statement unchanged
- 2026-11-18 b147: headless-run-loads-user-config attached from the OpenQodex repo study; statement unchanged
- 2026-11-18 b149: bounded-model-facade-for-extensions (technique) attached from the pi pod repo study; statement unchanged
- 2026-11-18 b157: refined with the smolvm repo study; statement unchanged
- 2026-11-18 c: tooling-persists-shell-secrets demoted to finding tooling-persists-shell-secrets, attached here ('pueue add copies the whole client environment' into plain-text state is one tool's mechanism, observed in code; it supports 'a long-lived daemon must not carry them across sessions'.)
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
