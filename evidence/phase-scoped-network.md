---
name: Separate network policy per phase
aliases: [inference-host allowlist]
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
Give the agent phase and the grading phase separate network policies. The agent's allowlist adds only the exact model inference host, so the outbound channel is closed while it works.

## Sources

- notes/items/gh-harbor-framework-harbor.md: Harbor's network policy, enforced in Docker by an egress-control sidecar
- notes/items/gh-zlab-princeton-sweeper-bench.md: an HTTPS CONNECT proxy permits only model-provider hosts during prediction; the verifier keeps host network (stated as not enforced)
- sources/repos/METR__task-standard.md: second study of the standard: without full_internet, only an LLM API, an API proxy or a hardened local progress server
- sources/repos/eth-sri__testsuitebench.md: a squid allowlist lets agent containers CONNECT only to the model API hosts; agent web tools off; evaluation has no network
- notes/items/gh-metr-task-standard.md: packages install at build time with internet; while the agent runs, only an LLM API, a proxy or a hardened local server, enforced by a per-container network and host firewall drop rules, Linux only
- +1 more like these: sources/repos/harbor-framework__harbor.md (later study: a restricted task auto-allows only the agent's declared inference hosts or base_url; Claude Code runs with WebSearch and WebFetch disallowed)
- sources/repos/microsoft__Loopsbench.md: solving reaches only model hosts and a task-scoped package gateway behind a frozen DNS snapshot; its docs say this does not certify search isolation, since any path on a model host stays open
- sources/repos/scaleapi__SWE-bench_Pro-os.md: V2 agent phase is no-network except the model endpoint, setup and verifier keep access; a host-side agent variant keeps the API key out of the sandbox

## History
- 2026-11-16 b8: created from Harbor
- 2026-11-16 b22: Sources line from the METR Task Standard
- 2026-11-16 b24: gained a Sources line from SWEeper-Bench
- 2026-11-17 b98: Sources line from a second METR task-standard study
- 2026-11-17 b124: Sources line from the TestSuiteBench repo study
- 2026-11-17 b130: Sources line from the Harbor repo study
- 2026-11-17 f-b130: the empty Harbor repo-study Sources line filled with what the study shows (verifier b130, log 17966); statement unchanged
- 2026-11-17 f-b130: the Harbor repo-study line kept as a +1 more line, since the six counted Sources lines leave no room under the cap
- 2026-11-18 b140: Sources line from the LoopsBench repo study
- 2026-11-18 b154: Sources line from the SWE Atlas repo study (past the counted cap); statement unchanged
- 2026-11-18 b154: Sources line from the SWE-bench Pro repo study; statement unchanged (past the counted cap)
- 2026-11-18 f-b154: verifier b154 (log 20476): SWE Atlas keeps package registries open and states no separate grading-phase policy, so it does not support an allowlist of only the inference host; scaleapi__SWE-Atlas line moved to bound-eval-sandbox-by-information; statement unchanged
