---
repo: trailofbits__necessist
url: https://github.com/trailofbits/necessist
commit: 3925e90036adbdffe5d8cc56eaa15df81be5f320
studied: 2026-11-16
files_read: [README.md, CHANGELOG.md, core/skills/necessist-audit/SKILL.md, core/src/skill.rs]
---
Necessist is a Rust tool that removes statements and method calls from tests and reruns them to find tests that still pass without them; it ships an experimental agent skill that has an LLM triage those passing removals.

## Items

### 1. technique: The agent skill is compiled into the tool binary, its version is pinned to the tool version by a unit test, and a CLI flag compares an installed copy by semver and rewrites it if outdated.
file: `core/src/skill.rs`
> const SKILL: &str = include_str!("../skills/necessist-audit/SKILL.md");
file: `core/src/skill.rs`
>     fn skill_version_is_necessist_version() {
>         let necessist_version = Version::from_str(env!("CARGO_PKG_VERSION")).unwrap();
>         assert_eq!(necessist_version, *SKILL_VERSION);
>     }
file: `README.md`
> The `necessist` binary contains the skill. Passing `--check-skill <PATH>` compares the skill at `<PATH>` to the contained one and reports which is newer; adding `--write` installs a missing skill or updates an outdated one.

### 2. technique: The triage skill treats tool output as leads, not bugs: a result is a "finding" only when four named elements are established, otherwise it is a "lead" with the missing evidence stated; uncertainty defaults to lead.
file: `core/skills/necessist-audit/SKILL.md`
> Do not infer that a passing removal is a bug merely because Necessist reports it.
file: `core/skills/necessist-audit/SKILL.md`
> Classify a result as a finding only when all of the following are established:
>
> - a specific intended contract, invariant, or behavior and its source;
> - the affected code or test location and the mechanism that violates it;
> - evidence connecting the Necessist removal to the behavior; and
> - consideration and rejection of reasonable benign explanations.
>
> If any required element is missing, classify the result as a lead and state what evidence is missing. When uncertain, classify the result as a lead.

### 3. technique: Before reporting, the agent must check that a stored tool result (location and removed text) still matches the current checkout, and mark mismatches stale rather than reasoning over outdated data; the report ends with counts including stale results.
file: `core/skills/necessist-audit/SKILL.md`
> 5. Before reporting a finding or lead, confirm that its recorded source location and removed text match the current checkout. If they do not, mark the result as stale and recommend rerunning Necessist. Otherwise, cite repository-relative locations and the evidence supporting the conclusion.
file: `core/skills/necessist-audit/SKILL.md`
> List leads separately. End with counts of passing removals examined, findings, results for which no bug was established, and stale results.

### 4. instance: The skill enumerates benign explanations the agent must rule out before calling a passing removal a bug, and warns that one rerun does not prove a flaky result stable (unmeasured).
file: `core/skills/necessist-audit/SKILL.md`
> 4. Consider benign explanations, including idempotence, duplicate setup, unreachable conditions, equivalent operations, nondeterminism, and persistent state. Do not treat a single rerun as proof that a flaky result is stable.
