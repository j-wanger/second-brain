---
name: "A hosted runner's layout is not a stable contract"
kind: technique
attached_to:
  - {to: pass-on-one-platform-not-another, as: technique}
---
A hosted runner's layout, such as a drive or path, can be removed and later restored by its provider. Probe for it at run time and keep a fallback rather than assuming it.

## Sources
- notes/items/gh-astral-sh-uv-blob-main-github-workflows-setup-dev-drive-ps1.md: a hosted runner image is a platform that changes: GitHub removed the D: drive from one Windows image and restored it a month later; the script probes for it at run time with a fallback

## History
- 2026-11-18 c: demoted from idea hosted-runner-layout-not-a-contract: "A hosted runner's layout, such as a drive ... can be removed and later restored by its provider" is one vendor's quirk; "probe for it at run time and keep a fallback" is a way to carry out "check on each target" from pass-on-one-platform-not-another.
