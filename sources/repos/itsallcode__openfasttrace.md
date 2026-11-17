---
repo: itsallcode__openfasttrace
url: https://github.com/itsallcode/openfasttrace
commit: e51e323b3b279997ab25cc55ac223ee0b172f7bd
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CONTRIBUTING.md, oft-self-trace.sh, .github/workflows/build.yml, .agents/skills/openfasttrace/SKILL.md, .agents/skills/openfasttrace-spec-driven-development/SKILL.md, .agents/skills/openfasttrace-reverse-specs/SKILL.md, .agents/skills/openfasttrace-reverse-specs/references/evidence_checklist.md, doc/changesets/610-allow-adding-plugins-via-configuration.md]
---
A Java requirement-tracing tool: specification items (feat, req, dsn, ...) declare what must cover them, and coverage tags in code and tests link back, so a trace shows what is unimplemented or untested. It ships agent skills that use the trace as a machine check on agent-driven spec, design and code work.

## Items

### 1. technique: Agent changes are checked by a machine trace: CI runs a self-trace over specs, code and tests and fails the build when requirement-to-implementation-to-test links are broken; AGENTS.md tells agents to run it
file: `.github/workflows/build.yml`
>       - name: Run self-trace
>         run: ./oft-self-trace.sh
file: `oft-self-trace.sh`
>   echo "Self-trace failed with status $status, see report at $report_file"
>   exit $status
file: `AGENTS.md`
>   - Review all changes with `./oft-self-trace.sh` to ensure tracing completeness.

### 2. instance: Spec-first agent workflow with mandatory human checkpoints: requirements, then design, then a per-issue changeset plan, then code; the plan template forces "stop and ask user for a review" after requirements and after design (unmeasured)
file: `.agents/skills/openfasttrace-spec-driven-development/SKILL.md`
> - [ ] <system requirements update>
> - [ ] Stop and ask user for a review of the system requirements
> - [ ] <design update>
> - [ ] Stop and ask user for a review of the design
file: `.agents/skills/openfasttrace-spec-driven-development/SKILL.md`
> If you cannot run a required verification step, state that clearly in the final report and leave the changeset task unchecked.

### 3. instance: When reverse-engineering specs from code, the agent keeps a source inventory, labels confidence by evidence agreement, records contradictions as open issues instead of resolving them silently, and must not invent coverage (unmeasured)
file: `.agents/skills/openfasttrace-reverse-specs/SKILL.md`
> The user guide is closest to product intent. If code and user guide disagree, prefer neither silently. Record the contradiction and ask the user to decide.
file: `.agents/skills/openfasttrace-reverse-specs/SKILL.md`
> 4. Do not add marker types that are not listed in the `dsn` item's `Needs`. If the observed project lacks the requested implementation or test evidence, do not invent coverage. Record the missing coverage in the design document's `Open Issues` section.
file: `.agents/skills/openfasttrace-reverse-specs/references/evidence_checklist.md`
> * High: user-facing docs and tests/code agree.
> * Medium: only one strong source exists, or source code and tests agree without user-facing docs.
> * Low: inferred from internal structure only, or sources conflict.

### 4. instance: Scope verification to the current phase: the agent runs traces with an artifact-type whitelist so downstream gaps that are out of scope for that phase do not count as failures (unmeasured)
file: `.agents/skills/openfasttrace-reverse-specs/SKILL.md`
> Run traces with the narrowest artifact scope for the current reverse-engineering phase. The `-a` switch is a whitelist of artifact types included in the scan.
file: `.agents/skills/openfasttrace-reverse-specs/SKILL.md`
> Expected result: feature, requirement, and scenario links are complete. Downstream design coverage is intentionally out of scope in this trace, even when scenarios declare `Needs: dsn`.

### 5. instance: Contribution policy accepts AI-assisted code but refuses PRs submitted directly by agents; a named human must be responsible and AI use must be disclosed (unmeasured)
file: `CONTRIBUTING.md`
> We **do not accept** contributions submitted directly by AI agents. A real person must always be responsible for the submitted code.
