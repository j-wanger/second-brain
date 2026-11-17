---
name: A relative-path containment check calls another drive inside
kind: finding
attached_to:
  - {to: pass-on-one-platform-not-another, as: evidence+}
---
The common check relative(base, file).startsWith("..") says a file on another Windows drive is inside the base, because relative returns the absolute target; it also calls a file named ..file.js outside.

## Sources
- notes/items/gh-eslint-rewrite-pull-59.md: ESLint upstream bug 18575, fixed in rewrite PR 59; confirmed from macOS with Node's path.win32, where relative("C:\dir","D:\dir\f.js") returns the absolute target

## History
- 2026-11-17 b77: created from ESLint rewrite PR 59
