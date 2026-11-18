---
name: A login status command reported a bogus token as logged in
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A coding-agent CLI's auth status read only local state and reported logged in for a bogus token, so only a real model call proved the login; the check became one print-mode turn with no tools and no session kept.

## Sources
- sources/repos/enes-alatas__spool.md: measured 2026-10-04 on CLI 2.1.288, ADR-0044

## History
- 2026-11-17 b123: created from the spool repo study
