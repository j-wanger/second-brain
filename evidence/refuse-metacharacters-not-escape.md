---
name: Refuse shell metacharacters in a Windows launch instead of escaping them
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
To launch a Windows .cmd or .bat shim safely, run cmd.exe /d /s /c with verbatim arguments and no shell option, and refuse quotes, %, !, CR, LF, NUL and trailing backslashes rather than escaping them.

## Sources
- notes/items/nodejs-org-api-deprecations-html-dep0190.md: a helper the note read builds cmd.exe /d /v:off /s /c with windowsVerbatimArguments; cross-spawn instead escapes metacharacters with ^ (read in code, unmeasured)

## History
- 2026-11-17 b83: created from Node DEP0190
