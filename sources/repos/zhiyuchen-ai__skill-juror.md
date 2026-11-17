---
repo: zhiyuchen-ai__skill-juror
url: https://github.com/zhiyuchen-ai/skill-juror
commit: d744917d4fef694f1e5b7bece80f87aacfb51a96
studied: 2026-11-16
files_read: [README.md, skill-for-skill/transform-skills/skill-for-skill-progressive-disclosure/SKILL.md, skill-for-skill/transform-skills/skill-for-skill-single-file/SKILL.md, scripts/behavior-unit-diff.mjs, scripts/build-harbor-artifact.mjs, src/data-prep/pd-harbor.ts, harbor_ext/claude_code_cached.py]
---
Data-preparation and runtime-capture toolkit for the SkillJuror paper, which measures how the organization of an agent skill (one flat SKILL.md vs progressive disclosure vs flattened source bundle vs no skill) changes Codex or Claude Code runtime behavior on Harbor tasks. Evaluation and judging modules are not released, so the repo holds no results.

## Items

### 1. instance: skill organization is treated as an experimental variable: the same skill content is materialized as single-file, progressive-disclosure and flattened-source variants plus source-bundle and no-skill controls, and agent trajectories are captured per variant (unmeasured)
file: `README.md`
> - `single-file`: a skill represented as one `SKILL.md` file. Compatibility alias: `baseline`.
> - `progressive-disclosure`: a skill with a compact entrypoint and references. Compatibility alias: `pd`.
> - `flatten-source`: a source skill bundle flattened for comparison. Compatibility alias: `origin-flat`.
>
> The runtime artifact builder can also materialize `source-bundle` and `no-skill` controls. Their directory aliases are `origin` and `noskill`.

### 2. instance: a progressive-disclosure skill keeps a short navigation-oriented SKILL.md (target 150 lines, under 220), names every reference file with a concrete loading trigger, and keeps searchable domain terms in the root (unmeasured)
file: `skill-for-skill/transform-skills/skill-for-skill-progressive-disclosure/SKILL.md`
> - Keep `SKILL.md` focused on overview, capability map, critical constraints, and concrete loading triggers.
> - Target 150 lines or fewer. If a task has many domains, keep it below 220 lines and move the rest to `references/`.
> - Every `references/*.md` file that the agent should use must be named in `SKILL.md` with a concrete trigger: when to open it, why, and what decision or operation it supports.
file: `skill-for-skill/transform-skills/skill-for-skill-progressive-disclosure/SKILL.md`
> - Preserve high-value search terms in the root trigger map. If detailed references use domain-specific acronyms, API names, helper command names, file-format terms, or alternate names, include those terms in the root `SKILL.md` near the reference that covers them. The root should be searchable by the terms a user or agent is likely to type, not only by expanded prose names.

### 3. technique: an agent-written skill rewrite is checked for semantic drift by diffing source and candidate as unordered sets of behavior units (code blocks, commands, schema keys, rule-bearing lines); risk is high above 0.18 missing or 0.35 added ratio with high-risk losses, or above 0.5 / 0.7 drift
file: `scripts/behavior-unit-diff.mjs`
>     missingWarnRatio: 0.18,
>     addedWarnRatio: 0.35,
file: `scripts/behavior-unit-diff.mjs`
>     if (/^(?:[-*]|\d+\.|#{1,6})\s+/.test(stripped) || /\b(?:must|never|always|required|critical|warning|schema|format|validate|verify|error|coordinate|threshold)\b/i.test(stripped)) {
>       addUnit(units, "important-line", stripped, file, index + 1, stripped);
file: `scripts/behavior-unit-diff.mjs`
>   const hasHighRiskLoss = highRiskMissing.length > 0 || highRiskAdded.length > 15;
>   const hasExtremeTextDrift = missingRatio > 0.5 || addedRatio > 0.7;
>   return {
>     level: reasons.length === 0 ? "low" : hasHighRiskLoss || hasExtremeTextDrift ? "high" : "medium",

### 4. technique: the skill-transformation agent task is rewarded 1 only if the acceptance check, the behavior-unit diff and a path-hygiene check (dangling paths, duplicate helpers) all pass; otherwise reward 0 and the failed output is archived
file: `src/data-prep/pd-harbor.ts`
>     "  node /root/tools/behavior-unit-diff.mjs --source /root/source-single-file --candidate /root/output/pd --out /logs/verifier/behavior-diff --fail-on-risk >> /logs/verifier/acceptance.stdout.txt 2>> /logs/verifier/acceptance.stderr.txt",
file: `src/data-prep/pd-harbor.ts`
>     "if [ \"$status\" -eq 0 ]; then",
>     "  tar -C /root/output/pd -czf /logs/verifier/pd.tar.gz .",
>     "  printf '1\\n' > /logs/verifier/reward.txt",
