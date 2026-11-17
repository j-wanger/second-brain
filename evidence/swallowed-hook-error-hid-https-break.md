---
name: A hook's own error suppression hid a broken transport
kind: finding
attached_to:
  - {to: test-under-users-conditions, as: evidence+}
  - {to: check-agent-config-in-code, as: evidence+}
---
A hook's own error suppression hid a certificate failure (curl exit 60) that disabled every completion and permission signal on HTTPS installs; 23 of 26 local workspaces carried the broken hook config, and every test instance used plain HTTP.

## Sources
- sources/repos/Ark0N__Codeman.md: docs/agent-control-plan.md; one developer's install, found by review agents during unrelated work

## History
- 2026-11-17 b88: created from the Codeman repo
