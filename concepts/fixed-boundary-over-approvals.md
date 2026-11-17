---
name: Hold an agent in a fixed boundary, not per-action approvals
aliases: [approval fatigue, sandbox instead of prompts]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
  - {hub: untrusted-input-steers-the-agent, role: also}
relations:
  - {to: lethal-trifecta, type: overlaps, why: "shared: an injected agent is contained by cutting its way out; differs: this one says to hold the cut as a fixed boundary instead of a person approving each action"}
  - {to: review-only-the-anomalies, type: overlaps, why: "shared: people asked to approve at volume stop reading; differs: there code clears expected changes and a person reads only the anomalies"}
  - {to: guard-the-boundary-out-of-reach, type: overlaps, why: "shared: the limit sits where the agent cannot switch it off; differs: that one checks each irreversible action, this one replaces per-action checks with a boundary"}
---
Replace per-action human approval with a fixed boundary the agent runs freely inside: people asked to approve often stop reading, while a boundary can contain even a successful injection. It needs both filesystem and network limits.

## Implementations
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: a coding agent's sandboxed shell uses OS primitives whose limits cover every child process; the vendor reports 84% fewer permission prompts internally, no method given
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: without network limits a hijacked agent sends out SSH keys; without filesystem limits it rewrites its sandbox config or startup files and escapes the network limit (unmeasured)
- bound: notes/items/gh-antfu-dev-container.md: a proxy cage with open egress by default stops token leaks, not data leaks; DNS still resolves outside names; a proxy-ignoring tool fails silently (documented limits)
- notes/items/gh-anthropics-sandbox-runtime.md: one process tree under OS limits, writes and network denied by default, domains allowlisted through local proxies
- bound: notes/items/gh-anthropics-sandbox-runtime.md: an allowlisted host such as github.com still allows exfiltration, and nesting in a container needs a weaker mode
- notes/items/gh-anthropics-claude-code-action.md: a CI agent gets a tool allowlist with no shell for output; side effects go through narrow comment-posting servers (unmeasured)
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: unattended runs cannot approve a new domain, so the allowlist must be fixed and fail closed (inferred)
- notes/items/gh-perplexityai-space.md: default-deny microVMs
- +16 more like these: notes/items/gh-antfu-dev-container.md (broker-only egress); notes/items/gh-berriai-litellm.md (host mounts, open network; avoid); notes/items/gh-dagger-container-use.md (prompt-rule confinement; avoid); notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md; notes/items/gh-trailofbits-claude-code-devcontainer.md (agent-removable firewall; avoid); notes/items/gh-trailofbits-coop.md (VM as blast radius); notes/items/openai-com-index-building-codex-windows-sandbox.md; notes/items/openai-com-index-securing-our-frontier-model-training-environment.md (layered perimeters); notes/items/gh-gastownhall-gastown.md; notes/items/gh-kayba-ai-agentic-context-engine.md; notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (text guard; avoid); notes/items/gh-mattpocock-sandcastle.md (filesystem only, network open); notes/items/gh-github-gh-aw.md (writes only through scoped jobs); notes/items/anthropic-com-engineering-effective-harnesses-for-long-running-agents.md (SDK sandbox and project-folder file permissions, plus a regex bash allowlist hook the note judges weaker than isolation (unmeasured))
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: pi has no permission prompts and relies on running the agent in a container (unmeasured)
- notes/items/gh-clash-sh-clash.md: clash's pre-edit hook answers ask, which stops an unattended agent until a person answers (the case to avoid, unmeasured)

- +5 more from lanes b39-b42 (listed without their own line): notes/items/anthropic-com-engineering-claude-code-auto-mode.md (a judge is not a sandbox); notes/items/arxiv-org-abs-2408-08435.md (exec in the host, avoid); notes/items/arxiv-org-abs-2503-18666.md (per-action stdin approval; avoid); notes/items/arxiv-org-abs-2603-00822.md (exec of model-written checks with user rights; avoid); notes/items/gh-resharma-contextcov.md (exec of model-written checks with user rights; avoid)
- notes/items/arxiv-org-abs-2611-01265.md: keep an enforced protected-file list fixed and short (generated files, files no task may change), since a wrongly drawn per-task boundary costs rounds (inferred)
- notes/items/gh-mksglu-context-mode.md: context-mode's 'sandbox' is a child process with a filtered env but full network and passed-through credentials, and its HTTP blocking is a regex; output isolation, not a boundary (the case to avoid)
- notes/items/docker-com-blog-why-microvms-the-architecture-behind-docker-sandboxes.md: one microVM per agent sandbox with its own kernel and private Docker daemon, so an agent can build containers without Docker-in-Docker or a host socket mount (vendor post, unmeasured)
- notes/items/arxiv-org-abs-2506-08837.md: the injection design-patterns paper lists user confirmation among general practices and says it suffers from fatigue and stealthy attacks (unmeasured)
- notes/items/newsletter-pragmaticengineer-com-p-building-claude-code-with-boris-cherny.md: command permissions are checked by static analysis against allowlists with project, user and company tiers, so allowlisted commands need no approval (unmeasured)
- notes/items/gh-nolabs-ai-nono.md: one unprivileged binary wraps any coding agent in a deny-default kernel sandbox (Seatbelt, Landlock) with one writable workdir, no container, VM or root
- notes/items/gh-nolabs-ai-nono.md: sandbox profiles allow network by default, so a profile left unlocked lets the agent reach anything; set block or an explicit allowlist and probe it (the case to avoid)
- notes/items/gh-smol-machines-smolvm.md: a per-workload VM with its own kernel is the boundary, not a prompt, so a coding agent can run with full permissions inside it
- notes/items/arxiv-org-abs-2610-10610.md: agents run in Docker with a fresh temp workdir bind mount, non-root uid, all capabilities dropped and no-new-privileges, trace copied out after; its bridge network left egress open (the case to avoid for network)
- notes/items/arxiv-org-abs-2605-09594.md: the note proposes giving sandboxed builders no package registry, or only an offline mirror of allowed packages, so a steered install fails loudly (inferred, untested)
- notes/items/gh-smtg-ai-claude-squad.md: auto-yes taps Enter on any permission prompt whose text matches, never looking at the command, and breaks silently when the wording changes (the case to avoid, unmeasured)
- notes/items/gh-smtg-ai-claude-squad.md: git worktrees separate files, not processes, network or home directory, so they are no isolation boundary for agents (the case to avoid, unmeasured)
- notes/items/gh-swe-agent-swe-rex.md: SWE-ReX binds its sandbox port on all host interfaces with only a bearer token, and sets no network restriction, read-only root or resource limits by default (the case to avoid, read from code)
- notes/items/gh-leaplabthu-absolute-zero-reasoner.md: AZR's executor is a Python process with an AST import ban that a determined program can evade; containment belongs at the isolation layer (unmeasured)
- notes/items/gh-dicklesworthstone-destructive-command-guard.md: dcg's own docs call its command-scanning hook a guardrail, not an enforcement boundary, since the model can write a script to disk to get around it (vendor admission, unmeasured)
- notes/items/gh-disler-claude-code-hooks-mastery.md: regex guards on rm and .env patterns are easy to bypass and block normal work; the note prefers isolation to scanning shell commands (unmeasured)
- notes/items/gh-trailofbits-claude-code-config.md: a security firm runs agents in bypass-permissions mode and rests safety on the sandbox or devcontainer; its README calls hooks not a security boundary but structured prompt injection (unmeasured)
- notes/items/anthropic-com-research-measuring-agent-autonomy.md: the authors argue against mandating per-action approval and for monitoring plus easy intervention (unmeasured policy argument)
- notes/items/gh-google-gvisor.md: gVisor's experimental sandboxexec API for running agent code defaults to external networking off, a 5 s start timeout and an env-var allowlist, with snapshot restore; not production-ready
- notes/items/gh-superradcompany-microsandbox.md: each sandbox is a microVM with its own kernel, not a shared-kernel container, reached only through fixed virtio devices; the guest agent can only answer the host (beta, read not run)
- notes/items/simonwillison-net-2026-jan-6-a-field-guide-to-sandboxes-for-ai.md: choose the isolation layer by threat model; containers share the host kernel, microVMs and gVisor guard against kernel escape, and for honest contamination rather than hostile escape a container is enough (the note's judgment)

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post; no idea covered replacing per-action approval with a boundary; hub agent-oversteps-its-limits (an approval people stop reading is a skippable check)
- 2026-11-16 b20: bounded with antfu/dev-container; statement unchanged
- 2026-11-16 b20: refined with the Claude Code GitHub Action; statement unchanged
- 2026-11-16 b20: refined and bounded with sandbox-runtime; statement unchanged
- 2026-11-16 b21: refined with LiteLLM; statement unchanged
- 2026-11-16 b21: refined with container-use (counted line); statement unchanged
- 2026-11-16 f-b20: refined with antfu/dev-container (counted line), moved from the Sources line of egress-proxy-outside-sandbox (verifier b20, log 2448); first sandboxing line tightened to fit the body cap, content unchanged; statement unchanged
- 2026-11-16 b22: refined with Sandcastle (counted line); statement unchanged
- 2026-11-16 b22: refined with the METR Task Standard (counted line; one bound gloss shortened for room); statement unchanged
- 2026-11-16 b22: refined with OpenShell (counted line; one bound gloss shortened for room); aggregate-denials-into-policy-proposals and approve-policy-change-by-new-findings (technique) attached; statement unchanged
- 2026-11-16 b22: refined with the Codex sandbox crates (counted line); paths-as-policy-parameters and seccomp-closes-side-channels (technique) attached; statement unchanged
- 2026-11-16 b22: hardened-container-flags (technique) attached from OpenHands; statement unchanged
- 2026-11-16 b23: refined with SPACE (counted line); two glosses shortened for room, content kept; statement unchanged
- 2026-11-16 f-b22: Sandcastle counted-line entry glossed as lacking the network limit (verifier b22, log 2713); statement unchanged
- 2026-11-16 f-b22: other Implementations glosses tightened to fit the body cap after the verifier b22 marks; no source dropped; statement unchanged
- 2026-11-16 b24: refined with Trail of Bits' devcontainer (counted line); two glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b24: refined with coop (counted line); three glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b25: refined with the Codex Windows sandbox post (counted line; one gloss shortened for room); enforce-no-network-by-principal and split-elevated-setup-from-runner (technique) attached; statement unchanged
- 2026-11-16 b25: refined with OpenAI's training-environment post (counted line; three glosses shortened for room); dns-channel-open-under-proxy-block and agents-found-many-containment-leaks (evidence-) attached, so "contains" became "can contain"; allowlist-dns-resolver and offline-web-copy (technique) attached
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 12 lines counted; glosses shortened, no source dropped
- 2026-11-16 f-b23: verifier b23 (log 2836): 'host mounts' restored to the LiteLLM gloss, cut by the b23 trim; statement unchanged
- 2026-11-16 b31: refined with Gas Town (counted line); statement unchanged
- 2026-11-16 b31: refined with the Agentic Context Engine repo (counted line: in-process exec sandbox its docstring calls not secure against escape); statement unchanged
- 2026-11-16 b32: overlaps relation to review-only-the-anomalies added (Google SWE book ch. 22); statement unchanged
- 2026-11-16 b35: refined with the PreToolUse secret-hook post (counted line: a text guard is not a boundary, the sandbox read limit is); text-guard-routed-by-scripts (evidence+) attached; two glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b36: refined with gh-aw (counted line; one older gloss shortened for room, wording only); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 s3: restored the signed-off text; the b25 rewording (made by a lane that did not know of the sign-off) is filed as proposal fixed-boundary-over-approvals@b25 for the owner
- 2026-11-16 b39: refined with the pi post; statement unchanged
- 2026-11-16 b41: refined with the Claude Code auto mode post; approval-prompts-mostly-approved and judge-misses-misread-consent (evidence+) attached; statement unchanged
- 2026-11-16 b41: refined with ADAS (counted line); statement unchanged
- 2026-11-16 b41: refined with AgentSpec (counted line); statement unchanged
- 2026-11-16 b41: refined with the ContextCov paper (counted line); statement unchanged
- 2026-11-16 b41: refined with the ContextCov repo (counted line); statement unchanged
- 2026-11-16 b42: refined with the reviewer habituation study (counted line); statement unchanged
- 2026-11-16 f-m-b35: claude-code-action and sandboxing 'unattended runs' entries unfolded back to full lines, and the second sandcastle lane gloss (no network limit) removed so it is listed once (verifier m-b35, log 5377); antfu bound limits confirmed present (verifier b36, log 4949); count +19 to +16; statement unchanged
- 2026-11-16 f-m-b35: Perplexity Space counted entry written out as a full line with its gloss unchanged, so the counted line sits past the first 8; count +16 to +15
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 3 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: evidence attached from the Claude Code agent view docs; statement unchanged
- 2026-11-16 b45: Implementations line from clash; statement unchanged
- 2026-11-16 f-b41: arxiv-org-abs-2503-18666 entry marked the case to avoid (verifier b41, log 5646); statement unchanged
- 2026-11-16 f-b41: arxiv-org-abs-2603-00822 entry marked the case to avoid (verifier b41, log 5693); statement unchanged
- 2026-11-16 f-b41: gh-resharma-contextcov entry marked the case to avoid (verifier b41, log 5705); statement unchanged
- 2026-11-16 f-b42: 2606-22721 entry removed (verifier b42, log 5894): it restated the attached finding reviewers-habituate-to-agent-prs; statement unchanged
- 2026-11-16 p: owner accepted proposal fixed-boundary-over-approvals@b25; statement replaced
- 2026-11-16 b49: Implementations line from Anthropic's long-running harness post; statement unchanged
- 2026-11-16 b52: refined with the boundary-contracts pilot; statement unchanged
- 2026-11-16 b53: refined with context-mode; statement unchanged
- 2026-11-16 b54: refined with Docker's microVM sandboxes post; statement unchanged
- 2026-11-16 b55: refined, Implementations line from the injection design-patterns paper
- 2026-11-16 b61: refined with the Pragmatic Engineer interview on building Claude Code; statement unchanged
- 2026-11-16 b63: refined with nono; statement unchanged
- 2026-11-16 b63: refined with smolvm; statement unchanged
- 2026-11-16 b63: refined with CABRA; statement unchanged
- 2026-11-16 b67: refined with Trust Me, Import This; statement unchanged
- 2026-11-16 b69: refined with Claude Squad; statement unchanged
- 2026-11-16 b69: refined with Claude Squad (second line); statement unchanged
- 2026-11-17 b69: refined with SWE-ReX; statement unchanged
- 2026-11-17 b70: refined with Absolute Zero Reasoner; statement unchanged
- 2026-11-17 f-b66: few-rulings-are-one-call-patterns detached (verifier b66, log 10181): it says nothing about per-action approval against a fixed boundary; statement unchanged
- 2026-11-17 b72: refined with dcg (Destructive Command Guard); statement unchanged
- 2026-11-17 b73: refined with the hooks-mastery repo study; statement unchanged
- 2026-11-17 b73: refined with the Trail of Bits Claude Code config study; statement unchanged
- 2026-11-17 b76: refined with Anthropic's Measuring AI agent autonomy in practice; statement unchanged
- 2026-11-17 b77: refined with gVisor; statement unchanged
- 2026-11-17 b78: refined with microsandbox; statement unchanged
- 2026-11-17 b78: refined with Willison's sandbox field guide post; statement unchanged
