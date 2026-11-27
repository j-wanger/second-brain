---
name: A pass on one platform may not hold on another
aliases: [platform-hidden bug, local green, target-only failure]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: holdout-matches-the-claim, type: borrows_from, why: "a pass supports a claim only as wide as the environments it ran in, as a score supports one only as wide as its held-out set"}
---
A pass on one platform supports only the claim its evidence warrants: a form valid where it was checked can fail on the target. Check relevant targets where their behaviour matters; a simulation tests one mechanism, not the product.

## Implementations
- notes/items/gh-nodejs-node-issues-31710.md: a raw absolute path is a valid relative URL on macOS and Linux, so path imports pass there and fail only on Windows; one repo lost four rounds to it
- notes/items/gh-astral-sh-uv-blob-main-github-workflows-setup-dev-drive-ps1.md: a hosted runner image is a platform that changes: GitHub removed the D: drive from one Windows image and restored it a month later; the script probes for it at run time with a fallback
- notes/items/gh-testing-library-jest-dom.md: toBeVisible under jsdom has no layout, so off-screen, zero-size or covered elements read as visible and a test can pass while a real user sees nothing
- notes/items/gh-testing-library-user-event.md: a test firing one synthetic event passes against code that breaks in a browser; user-event fires the whole chain, and its maintainers now advise real-browser tests where possible (unmeasured)
- notes/items/gh-isaacs-node-graceful-fs-blob-main-polyfills-js.md: graceful-fs gates its rename retry to win32 and its test pins only the give-up path, so the retry path runs only on Windows and no test proves it; platform-free helpers run the path everywhere (the case to avoid)
- notes/items/gh-isaacs-node-graceful-fs-blob-main-polyfills-js.md: an environment variable can force the Windows code path on any machine; the note prefers an injected seam for testing it (unmeasured)
- notes/items/nodejs-org-api-deprecations-html-dep0190.md: split Windows-only failures into platform behaviour and runtime-version skew, seen on runtime upgrades (unmeasured)

## History
- 2026-11-16 b46: created from Node issue 31710; no idea covered a check that passes on the development platform and fails on the target (key-pass-by-environment, a technique on bind-check-to-hash, was the nearest)
- 2026-11-16 b63: inherited-stdin-hang-windows-only (evidence+) attached from Node issue 56537; statement unchanged
- 2026-11-17 b77: refined with uv's setup-dev-drive script; statement unchanged
- 2026-11-17 b78: posix-pass-hid-windows-regression (evidence+) attached from Vitest issue 11901; statement unchanged
- 2026-11-17 b80: refined with jest-dom; statement unchanged
- 2026-11-17 b80: refined with user-event; statement unchanged
- 2026-11-17 b82: refined with the graceful-fs rename polyfill study (platform-gated path); statement unchanged
- 2026-11-17 b82: refined with the graceful-fs rename polyfill study (forcing the platform path); statement unchanged
- 2026-11-17 f-b77: verifier b77 (log 11842): uv runner-layout line moved to the new idea hosted-runner-layout-not-a-contract; one platform changing is not one platform differing from another; statement unchanged
- 2026-11-17 b83: refined with Node DEP0190; statement unchanged
- 2026-11-18 c: hosted-runner-layout-not-a-contract demoted to technique hosted-runner-layout-not-a-contract, attached here ("A hosted runner's layout, such as a drive ... can be removed and later restored by its provider" is one vendor's quirk; "probe for it at run time and keep a fallback" is a way to carry out "check on each target" from pass-on-one-platform-not-another.)
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/10 (sources/owner/2026-11-26-walkthrough-verification-10-reliable-diagnosable-tests.md); reviewer-accepted wording (review/verification-10-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
