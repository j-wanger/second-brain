---
name: Prompting could not cut a reviewer's nits without its critical comments
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
For one AI code reviewer, no prompt cut nit comments without also cutting critical ones, and few-shot examples of good and bad comments made things worse; the authors say the model copied surface features.

## Sources
- notes/items/greptile-com-blog-make-llms-shut-up.md: Greptile's vendor post, attempt 1; reported without numbers; a filter outside the model later worked (see feedback-filter-raised-address-rate)

## History
- 2026-11-17 b83: created from Greptile's post on cutting reviewer nits
