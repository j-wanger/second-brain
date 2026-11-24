---
type: feature
name: "Fixed sandbox around every agent"
project: second-brain
status: built
implemented_in: [".claude/settings.json"]
governed_by:
  - {concept: fixed-boundary-over-approvals, status: met, how: "OS sandbox on, no unsandboxed commands: writes only to the store, the lanes and the uv cache; network denied; a deny list on fetch, ssh, git push and credential paths.", check: "scripts/sandbox_check.sh"}
  - {concept: lethal-trifecta, status: partial, how: "Bash network is still denied to all domains, but since 2026-11-24 WebSearch and WebFetch are allowed (owner) for research agents that also read private notes, so a send-out leg exists through URLs and queries; briefs forbid putting store content in them, which is an instruction, not a boundary.", check: "scripts/sandbox_check.sh (Bash only)"}
  - {concept: guard-fails-closed, status: met, how: "failIfUnavailable is set, so a run without the sandbox fails rather than running open.", check: "scripts/sandbox_check.sh"}
  - {concept: records-out-of-the-agents-reach, status: partial, how: "The source notes and cloned repos are write-denied, so no agent can alter what verifiers read; log.jsonl and verify files stay in reach.", check: ".claude/settings.json"}
  - {concept: check-a-setting-by-its-effect, status: met, how: "Six probes (writes outside the store, to the notes and to settings, an ssh read, two network calls) must fail and a store write must succeed; batch open refuses to start otherwise.", check: "scripts/sandbox_check.sh, run by ./sb batch open"}
---
One project settings file puts every agent in a fixed OS sandbox: writes only to the store and lanes, source notes read-only, no network, and a deny list for fetch, remote and credential access.

## Gaps
- lethal-trifecta: web tools are allowed for agents that read private notes; only the brief keeps note content out of URLs. Since 2026-11-24 credentials, other agents' logins, browser profiles, mail and personal folders are unreadable to both shell and file tools (permissions deny + sandbox), so keys cannot leak this way; note content still could. A read allow-list (only named folders) is not enforceable in this Claude Code build: blockReadsOutsideWorkingDirectories also clamps shell commands to the project and cuts off uv, node and the research notes.
- records-out-of-the-agents-reach: the log and verdict files agents write are what gates read.

## Wanted demoted ideas
- recheck-instructions-on-every-release (technique on check-a-setting-by-its-effect): a harness release can silently change what these settings do, so their effect should be re-checked on each one.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-18 r2: check-a-setting-by-its-effect met by scripts/sandbox_check.sh, run by batch open
- 2026-11-22 r: fixed-boundary-over-approvals check pointed at code that tests it (scripts/sandbox_check.sh)
- 2026-11-22 r: lethal-trifecta check pointed at code that tests it (scripts/sandbox_check.sh)
- 2026-11-22 r: guard-fails-closed check pointed at code that tests it (scripts/sandbox_check.sh)
- 2026-11-24: lethal-trifecta met -> partial: owner lifted the WebSearch/WebFetch deny for research
- 2026-11-24: credential and personal-data paths denied to shell and file tools; sandbox_check.sh probes codex logins and browser profiles
