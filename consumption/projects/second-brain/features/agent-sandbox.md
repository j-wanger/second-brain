---
type: feature
name: "Fixed sandbox around every agent"
project: second-brain
status: built
implemented_in: [".claude/settings.json"]
governed_by:
  - {concept: fixed-boundary-over-approvals, status: met, how: "OS sandbox on, no unsandboxed commands: writes only to the store, the lanes and the uv cache; network denied; a deny list on fetch, ssh, git push and credential paths.", check: "scripts/sandbox_check.sh"}
  - {concept: lethal-trifecta, status: met, how: "Agents read private files and attacker-influenced notes, so the send-out leg is removed: all network domains are denied and fetch tools blocked.", check: "scripts/sandbox_check.sh"}
  - {concept: guard-fails-closed, status: met, how: "failIfUnavailable is set, so a run without the sandbox fails rather than running open.", check: "scripts/sandbox_check.sh"}
  - {concept: records-out-of-the-agents-reach, status: partial, how: "The source notes and cloned repos are write-denied, so no agent can alter what verifiers read; log.jsonl and verify files stay in reach.", check: ".claude/settings.json"}
  - {concept: check-a-setting-by-its-effect, status: met, how: "Six probes (writes outside the store, to the notes and to settings, an ssh read, two network calls) must fail and a store write must succeed; batch open refuses to start otherwise.", check: "scripts/sandbox_check.sh, run by ./sb batch open"}
---
One project settings file puts every agent in a fixed OS sandbox: writes only to the store and lanes, source notes read-only, no network, and a deny list for fetch, remote and credential access.

## Gaps
- records-out-of-the-agents-reach: the log and verdict files agents write are what gates read.

## Wanted demoted ideas
- recheck-instructions-on-every-release (technique on check-a-setting-by-its-effect): a harness release can silently change what these settings do, so their effect should be re-checked on each one.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-18 r2: check-a-setting-by-its-effect met by scripts/sandbox_check.sh, run by batch open
- 2026-11-22 r: fixed-boundary-over-approvals check pointed at code that tests it (scripts/sandbox_check.sh)
- 2026-11-22 r: lethal-trifecta check pointed at code that tests it (scripts/sandbox_check.sh)
- 2026-11-22 r: guard-fails-closed check pointed at code that tests it (scripts/sandbox_check.sh)
