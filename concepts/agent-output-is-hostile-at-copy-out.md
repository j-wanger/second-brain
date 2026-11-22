---
name: Treat agent output as hostile when the host copies it out
aliases: [copy-out safety, sync-out hardening, safe export of agent output]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: fixed-boundary-over-approvals, type: supports, why: "a sandbox boundary holds only if what the host takes back out of it is checked"}
  - {to: agent-writable-state-is-attack-surface, type: contrasts, why: "that one is state that steers the agent in later sessions; this one is output the host reads or applies now"}
---
When the host copies or applies what an agent wrote in its sandbox, treat it all as hostile: paths, symlinks, git metadata and names that can change between check and use. Careless copy-out lets the agent reach past its sandbox.

## Implementations
- notes/items/gh-dagger-container-use.md: single-file export gained its absolute and parent-path check only after a reported traversal bug (the case to avoid)
- notes/items/docker-com-blog-why-microvms-the-architecture-behind-docker-sandboxes.md: the default direct mode mounts the host folder read-write, and the vendor's docs warn the agent can plant git hooks, Makefile or package.json scripts that later run on the host (the case to avoid)
- sources/repos/microsoft__CABRA.md: the agent runs in a hardened container, but scoring then executes the generated code on the host outside it; the README only warns to score in a disposable environment (the case to avoid)
- notes/items/gh-mattpocock-sandcastle.md: Sandcastle states that sandbox output is untrusted and checks it at sync-out, failing the whole sync on a bad path (unmeasured)
- notes/items/gh-nanocoai-nanoclaw.md: the container owns every name under a read-write mount and can swap any for a symlink between a host check and the next syscall, so the host never addresses those trees by path string (unmeasured)
- notes/items/gh-openhands-openhands.md: the note reads the agent server's export rules (no symlinks, regular files only, .git credentials dropped) as a spec for copying output out safely (unmeasured)
- notes/items/gh-apple-container.md: a copy-out call pulls results across the VM boundary without any writable host mount
- notes/items/gh-betterleaks-betterleaks.md: Betterleaks' git source reads objects in-process and never runs git, hooks or textconv, so a scanned repository cannot run its own programs during the scan (unmeasured)
- +5 more like these: sources/repos/UKGovernmentBEIS__inspect_ai.md; sources/repos/alibaba__skill-up.md; sources/repos/microsoft__playwright-mcp.md; sources/repos/superradcompany__microsandbox.md; sources/repos/trailofbits__claude-code-devcontainer.md
- sources/repos/UKGovernmentBEIS__inspect_ai.md: Inspect: reach is not authorization; privileged components treat anything the agent could shape as data (unmeasured)
- sources/repos/alibaba__skill-up.md: the custom engine and the result it returns are untrusted: schema validation, paths re-confined at each use against symlink races, 50 MB and 200 MB artifact caps, secrets kept off command lines (unmeasured)
- sources/repos/microsoft__playwright-mcp.md: the triage agent runs with no write credentials and leaves intended GitHub calls in a file; a fresh job holding the app token checks them and makes them, never running code from the agent's artifact (unmeasured)
- sources/repos/superradcompany__microsandbox.md: a repo goes to a sandboxed agent only as the committed tree via git archive, without .git, credentials or untracked .env, and work returns as a patch checked with git apply --check (unmeasured)
- sources/repos/trailofbits__claude-code-devcontainer.md: README: synced transcripts stay container-authored text a later host session reads, and files planted under the shared .git folder can run on the host later, a deferred escape (unmeasured)

## History
- 2026-11-16 f-b22: created (verifier b22, missed item: Sandcastle, NanoClaw and OpenHands each say the host must treat agent output as hostile at copy-out, and no statement covered it; the five copy-out techniques stay where b21 and b22 put them until their unclear verdicts are settled)
- 2026-11-16 b36: validated-write-requests (technique) attached from gh-aw; statement unchanged
- 2026-11-16 b54: refined with Docker's microVM sandboxes post; statement unchanged
- 2026-11-16 b54: agent-works-on-private-clone (technique) attached from Docker's microVM sandboxes post; statement unchanged
- 2026-11-16 b63: refined with apple/container; statement unchanged
- 2026-11-16 b64: refined with the Betterleaks code study; statement unchanged
- 2026-11-17 b75: evidence attached from revdiff; statement unchanged
- 2026-11-17 b107: Implementations line from the Inspect repo; statement unchanged
- 2026-11-17 b112: refined with the skill-up repo study; statement unchanged
- 2026-11-17 b115: privileged-writer-applies-packaged-edits (technique) attached from the autofix.ci action repo study; statement unchanged
- 2026-11-17 b116: sandbox-results-as-json-not-pickle (technique) attached from the assure-harness repo note; statement unchanged
- 2026-11-18 b140: Implementations line from the CABRA repo study; statement unchanged
- 2026-11-18 b142: refined with the playwright-mcp repo study; statement unchanged
- 2026-11-18 b149: interpret-model-code-never-eval (technique) attached from the benchmark-test-weakening repo study; statement unchanged
- 2026-11-18 b149: mask-then-deny-proof-bypass-tokens (technique) attached from the SpecGuard repo study; statement unchanged
- 2026-11-18 b158: microsandbox handoff line added; statement unchanged
- 2026-11-18 b160: Implementations line from the trailofbits claude-code-devcontainer repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
