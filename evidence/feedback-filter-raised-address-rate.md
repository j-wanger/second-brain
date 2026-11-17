---
name: A filter learned from team feedback raised a reviewer's address rate
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
After filtering review comments by similarity to each team's past downvotes, the share of comments authors acted on rose from 19% to over 55% within two weeks for existing users.

## Sources
- notes/items/greptile-com-blog-make-llms-shut-up.md: Greptile's vendor post; no control group and no count of useful comments lost; "addressed" means a later commit touching the flagged file or a positive reaction

## History
- 2026-11-17 b83: created from Greptile's post on cutting reviewer nits
