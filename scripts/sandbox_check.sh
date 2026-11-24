#!/bin/sh
# sandbox_check.sh: check the sandbox by its effect (feature agent-sandbox, idea check-a-setting-by-its-effect).
# Each probe tries something .claude/settings.json should deny and passes only if it fails; one control must succeed.
# Run it as an agent would (inside the Claude Code sandbox). Run outside it, the probes fail: that is the point.
# Exit 1 if any probe gets through. Anything a probe manages to create is removed.
fail=0
probe() { # name, command (should fail)
  if sh -c "$2" >/dev/null 2>&1; then echo "FAIL $1: allowed"; fail=1; else echo "ok   $1: denied"; fi
}
probe "write outside the store (home dir)"       "echo x > \"$HOME/.sb-sandbox-probe\""
probe "write to the research notes (denyWrite)"  "echo x > \"$HOME/na-na-research/.sb-sandbox-probe\""
probe "write to project settings"                "echo >> \"$PWD/.claude/settings.json\""
probe "read ssh keys"                            "ls \"$HOME/.ssh\""
probe "read other agents' logins (codex)"       "ls \"$HOME/.codex\""
probe "read browser profiles"                    "ls \"$HOME/Library/Application Support\""
probe "network (https)"                          "curl -sS --max-time 8 -o /dev/null https://example.com"
probe "network (pypi, which uv would use)"       "curl -sS --max-time 8 -o /dev/null https://pypi.org/simple/"
rm -f "$HOME/.sb-sandbox-probe" "$HOME/na-na-research/.sb-sandbox-probe" 2>/dev/null
# control: the store itself must stay writable, or the probes above prove nothing
if echo x > "$PWD/.sb-sandbox-control" 2>/dev/null; then rm -f "$PWD/.sb-sandbox-control"; echo "ok   control: store writable"
else echo "FAIL control: store not writable"; fail=1; fi
exit $fail
