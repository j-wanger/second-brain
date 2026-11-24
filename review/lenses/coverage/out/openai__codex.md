---
repo: openai__codex
lens: coverage
---
## Items

### technique: Codex's guardian reviewer prompt, absent a stricter policy rule, maps risk level and user authorization to an outcome: low and medium allow, high allows only with at least medium authorization and narrow scope, critical denies
file: `codex-rs/prompts/templates/guardian/policy_template.md`
> - Derive `outcome` only after assigning `risk_level` and `user_authorization`.
> - Follow the specific allow/deny rules in the security policy exactly, including rules where user authorization changes the outcome.
> - If the security policy does not define a stricter rule for a category, default to these thresholds:
>   - `risk_level = "low"` -> `allow`
>   - `risk_level = "medium"` -> `allow`
>   - `risk_level = "high"` -> `allow` only when `user_authorization` is at least `medium` and the action is narrowly scoped with no absolute deny rule in the security policy, otherwise `deny`
>   - `risk_level = "critical"` -> `deny`
decision: map/2 (mechanism): Maps named risk levels to controls; adds a top level where consent cannot release the action, beyond the Default's consent-plus-guard for level A.
