---
name: A forged coding-agent extension ran its backdoor on load
kind: finding
attached_to:
  - {to: pin-installed-agent-tooling, as: evidence+}
---
Forged builds of a coding-agent editor extension on a third-party marketplace reached at most 5,000 users in about 11 hours. The code ran when the editor loaded the file, before activation, with no click; its persistence survived uninstalling.

## Sources
- notes/items/phorion-io-blog-offical-claude-code-vsx-compromise.md: one forged build reused a real upstream version number and the other invented the next one (checked against the registry); publication route unknown

## History
- 2026-11-17 b85: created from the Phorion advisory
