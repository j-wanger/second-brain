---
name: Settings calls reported success while a protection layer dropped them
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
One build script turned antivirus scanning off on every image; a live readback found real-time protection off on two server images but still on for the Windows 11 Arm64 image, where Tamper Protection silently dropped the calls.

## Sources
- notes/items/gh-actions-runner-images-blob-main-images-windows-scripts-build-configure-window.md: the script never reads the state back and no image test pins it; one dated live check (2026-07-03)
- notes/items/gh-actions-runner-images-issues-14326.md: the issue thread where the calls were shown to "appear to succeed" and the maintainer's readback; images change weekly

## History
- 2026-11-16 b11: created from the runner-images Defender script
