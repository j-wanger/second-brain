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
  - {to: guard-the-boundary-out-of-reach, type: overlaps, why: "shared: the limit sits where the agent cannot switch it off; differs: that one checks each irreversible action, this one replaces per-action checks with a boundary"}
---
Replace per-action human approval with a fixed boundary the agent runs freely inside: people asked to approve often stop reading, while a boundary can contain even a successful injection. It needs both filesystem and network limits.

## Implementations
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: a coding agent's sandboxed shell uses OS primitives whose limits cover every child process; the vendor reports 84% fewer permission prompts internally, no method given
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: without network limits a hijacked agent sends out SSH keys; without filesystem limits it rewrites its sandbox config or shell startup files and escapes the network limit (unmeasured)
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: unattended runs cannot approve a new domain, so the allowlist is fixed and fails closed (the note's inference)
- bound: notes/items/gh-antfu-dev-container.md: a proxy cage with open egress by default stops token leaks, not data leaks; container DNS still resolves outside names; a tool ignoring the proxy fails silently, read as an agent failure (documented limits; the note's reading)
- notes/items/gh-anthropics-claude-code-action.md: a CI agent gets a tool allowlist with no shell for output; side effects go through narrow servers that update one comment by id or post inline comments (unmeasured)
- notes/items/gh-anthropics-sandbox-runtime.md: one process tree under OS limits, writes and network denied by default, domains allowlisted through local proxies
- bound: notes/items/gh-anthropics-sandbox-runtime.md: an allowlisted host such as github.com still allows exfiltration, and nesting in a container needs a weaker mode
- +8 more like these: notes/items/gh-antfu-dev-container.md (broker-only egress); notes/items/gh-berriai-litellm.md (open network; avoid); notes/items/gh-dagger-container-use.md (prompt-rule confinement; avoid); notes/items/gh-mattpocock-sandcastle.md; notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md; notes/items/gh-perplexityai-space.md (default-deny microVMs)
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: for unattended runs nobody can approve new domains, so the allowlist is fixed and fails closed (inferred)
- bound: notes/items/gh-antfu-dev-container.md: a proxy cage with open egress by default stops token leaks, not data leaks; container DNS still resolves outside names; a tool ignoring the proxy fails silently, read as an agent failure (documented limits; the note's reading)
- notes/items/gh-anthropics-claude-code-action.md: a CI agent gets a tool allowlist with no shell for output; side effects go through narrow servers that update one comment by id or post inline comments (unmeasured)
- notes/items/gh-anthropics-sandbox-runtime.md: one process tree under OS limits, writes and network denied by default, domains allowlisted through local proxies
- bound: notes/items/gh-anthropics-sandbox-runtime.md: an allowlisted host like github.com still allows exfiltration, and nesting in a container needs a weaker mode
- +7 more like these: notes/items/gh-antfu-dev-container.md (broker-only egress); notes/items/gh-berriai-litellm.md (host mounts, open network; avoid); notes/items/gh-dagger-container-use.md (prompt-rule confinement; avoid); notes/items/gh-mattpocock-sandcastle.md (filesystem only, network open); notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: without network limits a hijacked agent sends out SSH keys; without filesystem limits it rewrites its sandbox config or startup files and escapes the network limit (unmeasured)
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: for unattended runs no one can approve a new domain, so the allowlist is fixed and fails closed (inferred)
- bound: notes/items/gh-antfu-dev-container.md: a proxy cage with open egress by default stops token leaks, not data leaks; DNS still resolves outside names; a proxy-ignoring tool fails silently, read as an agent failure (documented limits)
- notes/items/gh-anthropics-claude-code-action.md: a CI agent gets a tool allowlist with no shell for output; side effects go through narrow servers that update one comment by id or post inline comments (unmeasured)
- notes/items/gh-anthropics-sandbox-runtime.md: one process tree under OS limits, writes and network denied by default, domains allowlisted through local proxies
- bound: notes/items/gh-anthropics-sandbox-runtime.md: an allowlisted host such as github.com still allows exfiltration, and nesting in a container needs a weaker mode
- +9 more like these: notes/items/gh-antfu-dev-container.md (broker-only egress); notes/items/gh-berriai-litellm.md (host mounts, open network; avoid); notes/items/gh-dagger-container-use.md (prompt-rule confinement, avoid); notes/items/gh-mattpocock-sandcastle.md; notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md; notes/items/gh-trailofbits-claude-code-devcontainer.md (agent-removable firewall; avoid); notes/items/gh-trailofbits-coop.md (VM as blast radius)
- bound: notes/items/gh-anthropics-sandbox-runtime.md: an allowlisted host (github.com) still allows exfiltration, and nesting in a container needs a weaker mode
- +9 more like these: notes/items/gh-antfu-dev-container.md (broker egress); notes/items/openai-com-index-building-codex-windows-sandbox.md; notes/items/openai-com-index-securing-our-frontier-model-training-environment.md (layered perimeters, unmeasured); notes/items/gh-berriai-litellm.md (avoid); notes/items/gh-dagger-container-use.md (prompt-only; avoid); notes/items/gh-mattpocock-sandcastle.md; notes/items/gh-metr-task-standard.md; notes/items/gh-nvidia-openshell.md; notes/items/gh-openai-codex.md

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
