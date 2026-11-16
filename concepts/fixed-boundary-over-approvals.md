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
Replace per-action human approval with a fixed boundary the agent runs freely inside: people asked to approve often stop reading, while a boundary contains even a successful injection. It needs both filesystem and network limits.

## Implementations
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: a coding agent's sandboxed shell uses OS primitives whose limits cover every child process; the vendor reports 84% fewer permission prompts internally, no method given
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: without network limits a hijacked agent sends out SSH keys; without filesystem limits it rewrites its sandbox config or startup files and escapes the network limit (unmeasured)
- bound: notes/items/gh-antfu-dev-container.md: a proxy cage with open egress by default stops token leaks, not data leaks; DNS still resolves outside names; a proxy-ignoring tool fails silently (documented limits)
- notes/items/gh-anthropics-sandbox-runtime.md: one process tree under OS limits, writes and network denied by default, domains allowlisted through local proxies
- bound: notes/items/gh-anthropics-sandbox-runtime.md: an allowlisted host such as github.com still allows exfiltration, and nesting in a container needs a weaker mode
- +19 more like these: notes/items/gh-antfu-dev-container.md (broker-only egress); notes/items/gh-berriai-litellm.md (host mounts, open network; avoid); notes/items/gh-dagger-container-use.md (prompt-rule confinement; avoid); notes/items/gh-mattpocock-sandcastle.md (no network limit); notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md; notes/items/gh-perplexityai-space.md (default-deny microVMs); notes/items/gh-trailofbits-claude-code-devcontainer.md (agent-removable firewall; avoid); notes/items/gh-trailofbits-coop.md (VM as blast radius); notes/items/openai-com-index-building-codex-windows-sandbox.md; notes/items/openai-com-index-securing-our-frontier-model-training-environment.md (layered perimeters); notes/items/gh-gastownhall-gastown.md; notes/items/gh-kayba-ai-agentic-context-engine.md; notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (text guard; avoid); notes/items/gh-mattpocock-sandcastle.md (filesystem only, network open); notes/items/gh-github-gh-aw.md (writes only through scoped jobs); notes/items/anthropic-com-engineering-claude-code-sandboxing.md (unattended allowlist fails closed, inferred); notes/items/gh-anthropics-claude-code-action.md (no-shell allowlist, unmeasured)
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: pi has no permission prompts and relies on running the agent in a container (unmeasured)
- +24 more like these: notes/items/gh-antfu-dev-container.md (broker-only egress); notes/items/gh-berriai-litellm.md (host mounts, open network; avoid); notes/items/gh-dagger-container-use.md (prompt-rule confinement; avoid); notes/items/gh-mattpocock-sandcastle.md (no network limit); notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md; notes/items/gh-perplexityai-space.md (default-deny microVMs); notes/items/gh-trailofbits-claude-code-devcontainer.md (agent-removable firewall; avoid); notes/items/gh-trailofbits-coop.md (VM as blast radius); notes/items/openai-com-index-building-codex-windows-sandbox.md; notes/items/openai-com-index-securing-our-frontier-model-training-environment.md (layered perimeters); notes/items/gh-gastownhall-gastown.md; notes/items/gh-kayba-ai-agentic-context-engine.md; notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (text guard; avoid); notes/items/gh-mattpocock-sandcastle.md (filesystem only, network open); notes/items/gh-github-gh-aw.md (writes only through scoped jobs); notes/items/anthropic-com-engineering-claude-code-sandboxing.md (unattended allowlist fails closed, inferred); notes/items/gh-anthropics-claude-code-action.md (no-shell allowlist, unmeasured); notes/items/anthropic-com-engineering-claude-code-auto-mode.md (a judge is not a sandbox); notes/items/arxiv-org-abs-2408-08435.md (exec in the host, avoid); notes/items/arxiv-org-abs-2503-18666.md; notes/items/arxiv-org-abs-2603-00822.md; notes/items/gh-resharma-contextcov.md
- +20 more like these: notes/items/gh-antfu-dev-container.md (broker-only egress); notes/items/gh-berriai-litellm.md (host mounts, open network; avoid); notes/items/gh-dagger-container-use.md (prompt-rule confinement; avoid); notes/items/gh-mattpocock-sandcastle.md (no network limit); notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md; notes/items/gh-perplexityai-space.md (default-deny microVMs); notes/items/gh-trailofbits-claude-code-devcontainer.md (agent-removable firewall; avoid); notes/items/gh-trailofbits-coop.md (VM as blast radius); notes/items/openai-com-index-building-codex-windows-sandbox.md; notes/items/openai-com-index-securing-our-frontier-model-training-environment.md (layered perimeters); notes/items/gh-gastownhall-gastown.md; notes/items/gh-kayba-ai-agentic-context-engine.md; notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (text guard; avoid); notes/items/gh-mattpocock-sandcastle.md (filesystem only, network open); notes/items/gh-github-gh-aw.md (writes only through scoped jobs); notes/items/anthropic-com-engineering-claude-code-sandboxing.md (unattended allowlist fails closed, inferred); notes/items/gh-anthropics-claude-code-action.md (no-shell allowlist, unmeasured); notes/items/arxiv-org-abs-2606-22721.md (approval gate weakens with exposure)
- notes/items/gh-anthropics-claude-code-action.md: a CI agent gets a tool allowlist with no shell for output; side effects go through narrow comment-posting servers (unmeasured)
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: unattended runs cannot approve a new domain, so the allowlist must be fixed and fail closed (inferred)
- notes/items/gh-perplexityai-space.md: default-deny microVMs
- +15 more like these: notes/items/gh-antfu-dev-container.md (broker-only egress); notes/items/gh-berriai-litellm.md (host mounts, open network; avoid); notes/items/gh-dagger-container-use.md (prompt-rule confinement; avoid); notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md; notes/items/gh-trailofbits-claude-code-devcontainer.md (agent-removable firewall; avoid); notes/items/gh-trailofbits-coop.md (VM as blast radius); notes/items/openai-com-index-building-codex-windows-sandbox.md; notes/items/openai-com-index-securing-our-frontier-model-training-environment.md (layered perimeters); notes/items/gh-gastownhall-gastown.md; notes/items/gh-kayba-ai-agentic-context-engine.md; notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (text guard; avoid); notes/items/gh-mattpocock-sandcastle.md (filesystem only, network open); notes/items/gh-github-gh-aw.md (writes only through scoped jobs)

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
