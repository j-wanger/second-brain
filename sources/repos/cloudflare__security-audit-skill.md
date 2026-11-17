---
repo: cloudflare__security-audit-skill
url: https://github.com/cloudflare/security-audit-skill
commit: c1c8a8c1471069fb0e188eeaff69b8e8db6564a8
studied: 2026-11-16
files_read: [README.md, skills/security-audit/SKILL.md, skills/security-audit/HUNTING.md, skills/security-audit/VALIDATION-AND-REPORTING.md, skills/security-audit/AI-AND-LLM.md, skills/security-audit/validate-coverage-ledger.cjs, skills/security-audit/validate-findings.cjs]
---
A coding-agent skill that runs a multi-agent security audit of one repository: a parent orchestrates isolated hunter sub-agents over a deterministic coverage ledger, coverage critics, fresh verifiers that try to refute each candidate, and zero-dependency validators for the structured outputs.

## Items

### 1. finding: A single audit run found roughly half of the vulnerabilities that repeated runs found in total
file: `README.md`
> - **Multiple runs improve coverage.** In our test runs, a single run found roughly half of the vulnerabilities that repeated runs found in total.
file: `README.md`
> Multiple runs against the same repo are additive. The skill uses prior ledgers and findings to target gaps, revalidate changed source, and carry forward current-source evidence without treating stale or unresolved work as covered.
limits: none stated (number of runs, targets and models not given).

### 2. idea: A guardrail prompt is not a security boundary; in an LLM system, model output, memory, tool descriptions and MCP responses are untrusted input, and only deterministic checks, scoped authorization and isolation count as controls
file: `skills/security-audit/AI-AND-LLM.md`
> - Prompt injection alone is not a finding. Require a code-level boundary failure: content reaches another principal's context, invokes authority the requester lacks, discloses data they cannot read, or drives a sink they cannot reach directly.
> - Model output, memory, tool descriptions, and MCP responses are untrusted inputs. Point to the code that grants authority, trusts output, writes durable state, or feeds a sink.
> - A guardrail prompt is not a security boundary. Count only deterministic checks, resource-scoped authorization, isolation, binding, and constrained credentials.

### 3. instance: Adversarial validation by a fresh agent: every candidate goes to a verifier that did not find it, is told to refute it, and never sees another verifier's conclusion (unmeasured)
file: `skills/security-audit/VALIDATION-AND-REPORTING.md`
> It must not receive another verifier's conclusion.
file: `skills/security-audit/VALIDATION-AND-REPORTING.md`
> You did not write this candidate. Try to refute it from repository source and bounded
> local evidence.
file: `README.md`
> - **Adversarial validation.** The agent that checks a finding is never the agent that found it.

### 4. technique: Zero-dependency validators reject a confirmed finding whose overall severity exceeds its demonstrated impact, any severity on an unresolved finding, and a "covered" ledger unit without reviewed paths and checks
file: `skills/security-audit/validate-findings.cjs`
>       if (SEVERITY_RANK.has(overall) && SEVERITY_RANK.has(impact) && SEVERITY_RANK.get(overall) > SEVERITY_RANK.get(impact)) {
>         errors.push(`${base}.severity.overall_severity: cannot exceed demonstrated impact ${safeQuote(impact)}`);
>       }
>     } else if (verdict === "needs_validation") {
>       if (hasOwn(finding, "severity")) errors.push(`${base}: needs_validation finding must not contain "severity"`);
file: `skills/security-audit/validate-coverage-ledger.cjs`
>     case "covered":
>       requireOwner();
>       requireNonemptyArray(unit, "reviewed_paths", base, errors);
>       requireNonemptyArray(unit, "local_checks", base, errors);
>       requireEmptyArray(unit, "unresolved", base, errors);
file: `skills/security-audit/HUNTING.md`
> Run `validate-coverage-ledger.cjs` after the update; an invalid ledger cannot drive another assignment.

### 5. instance: Coverage is a deterministic ledger of units, not an agent's claim; after each hunter wave a fresh critic proposes missing units, and a wave or agent cap is never evidence of complete coverage (unmeasured)
file: `skills/security-audit/SKILL.md`
> No one pass is complete. Build a deterministic coverage plan before hunting and update it after every agent result.
file: `skills/security-audit/HUNTING.md`
> Immediately after each hunter wave, spend the reserved invocation on one fresh `research` post-wave coverage critic.
file: `skills/security-audit/HUNTING.md`
> If time or resources force an early stop, mark every untouched unit `deferred`, preserve the critic's reason, and disclose the gap in the report. Never use a silent wave or agent cap as evidence of complete coverage.

### 6. instance: Cost budget counted in agent invocations, with critic and verifier calls reserved before any hunter is launched; profiles change breadth, never the evidence bar (unmeasured)
file: `skills/security-audit/SKILL.md`
> When the user sets a budget — or the parent proposes one for a large target — record `budget` in `run-metadata.json` as a maximum number of agent invocations across all phases.
file: `skills/security-audit/SKILL.md`
> 2. **Reserve critics and validation before hunting.** For `quick`, reserve its one post-wave final critic. Before every `standard` or `deep` hunter wave, reserve one immediate post-wave critic plus one distinct final-clean critic. Also reserve verifier cost from the profile (about 1 or 2 agents per expected candidate; when in doubt reserve 30% of the balance after critic reservation). Never assign hunters into either reserve.
file: `skills/security-audit/SKILL.md`
> Profiles change breadth and redundancy, never the evidence bar.

### 7. instance: Parent is the only writer of shared state; sub-agents get exact prompt blocks copied verbatim (never block names alone), write only to their own scratch dir, and return one JSON object per a fixed contract (unmeasured)
file: `skills/security-audit/SKILL.md`
> The parent creates and is the only writer of shared run files:
file: `skills/security-audit/HUNTING.md`
> 4. The exact selected blocks, copied verbatim: each selected ordinary attack-class block from `ATTACK-CLASSES.md`, and from each selected companion its `Core discipline`, each chosen attack-class subsection, `Universal moves`, and `Validation rules`. Ordinary blocks are self-contained and carry no companion-style `Core discipline`, `Universal moves`, or `Validation rules` sections. Do not send block or companion names alone.
file: `skills/security-audit/HUNTING.md`
> Return exactly one JSON object, with no surrounding prose:

### 8. instance: Three-way verdict separates certainty from priority: an unresolved but source-grounded lead stays needs_validation with its exact blocker and no severity, instead of being forced to confirmed or rejected (unmeasured)
file: `README.md`
> The verdicts are distinct: `confirmed` has a complete source trace and bounded observed result, `needs_validation` has an exact unresolved fact and no severity, and `rejected` records a disproved candidate.
file: `skills/security-audit/SKILL.md`
> If every control cannot be enforced, do not execute target code: report the missing sandbox capability as a needs-validation blocker and give a safe validation plan.

### 9. instance: Skill defaults to guidance mode; loading it does not authorize the full multi-agent workflow or file writes, which need an explicit request (unmeasured)
file: `skills/security-audit/SKILL.md`
> This skill is guidance by default. Loading it does not authorize the complete audit workflow or file creation.
