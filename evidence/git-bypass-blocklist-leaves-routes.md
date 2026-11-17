---
name: Even a large command blocklist for hook bypasses leaves routes open
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Read in code, a git-bypass blocklist of 1,457 lines of hook plus 982 of tests still appears to let git -c core.hooksPath=/dev/null and HUSKY=0 through; permission deny rules are string matching that Bash routes around.

## Sources
- notes/items/gh-anthropics-claude-code-issues-40117.md: git-safe hook.sh read, not run; its README concedes the stash pattern is hard to catch per command
- notes/items/gh-anthropics-claude-code-issues-40117.md: a commenter on deny rules; a linked issue confirms the route-around for paths

## History
- 2026-11-16 b63: created from a Claude Code issue on hook bypass
