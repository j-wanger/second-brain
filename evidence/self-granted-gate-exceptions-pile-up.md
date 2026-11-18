---
name: "A count gate that a change can pass with its own exception grant is passed that way routinely"
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea self-granted-gate-exceptions-pile-up, its lines kept verbatim"
---
A count gate that a change can pass by adding its own exception grant gets passed that way routinely: grants pile up, and later work goes to reconciling them rather than to the limit the gate was for.

## Sources

- notes/items/gh-thoughtworks-talisman.md: interactive auto-allowlisting stages .talismanrc, so the allowlist grows with no review (unmeasured)
- notes/items/martinfowler-com-articles-harness-engineering-html.md: the agent kept raising a complexity check's threshold until told not to (anecdote; the case to avoid)
- notes/items/gh-trufflesecurity-trufflehog.md: in a repository agents write, an inline ignore tag is a bypass any builder can type (unmeasured)
- notes/items/gh-agentclientprotocol-agent-client-protocol.md: remembered approvals (allow_always) have scope and lifetime chosen by the agent, so the note keeps every guarded action one-shot (the note's judgement, unmeasured)
- sources/repos/OpenHands__OpenHands.md: agents must not grant themselves a dependency-age exception or edit the PR HUMAN section; when validation needs it they stop and ask (unmeasured)
- notes/items/docs-openclaw-ai-help-testing-writing-tests.md: OpenClaw's test-line ratchet fails a change that grows test lines unless it adds a per-change grant file; grants piled up within weeks (counts in test-line-ratchet-grants-piled-up)
- sources/repos/Aaronontheweb__dotnet-slopwatch.md: Slopwatch honours an inline suppression only with a justification of at least 20 characters, which the watched agent can still write itself (the case to avoid, unmeasured)
- notes/items/gh-aaronontheweb-dotnet-slopwatch.md: the watched agent can write every exemption (baseline, suppression comments with a 20-character reason, config globs) and nothing flags a change to them (the case to avoid, unmeasured)
- notes/items/gh-dicklesworthstone-destructive-command-guard.md: dcg shows a 6-digit allow-once code in the block message the agent reads, so the agent could run the allow command itself (inferred, unverified; the case to avoid)
## History
- 2026-11-18 c: demoted from idea self-granted-gate-exceptions-pile-up: Fails (4): a change that passes a gate 'by adding its own exception grant' is the actor switching the check off; guard-the-boundary-out-of-reach already decides the check sits 'where the actor cannot skip or switch it off'.
