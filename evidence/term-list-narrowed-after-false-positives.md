---
name: A regex term list was mostly tuned by narrowing after false positives
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Of 14 commits that changed a blocked-term regex list over three and a half years, about half narrowed a pattern after a substring false positive, most of them in the first three months.

## Sources
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: one repository's history, counted by the note author

## History
- 2026-11-16 b43: created from ChromiumOS repohooks' blocked-terms check
