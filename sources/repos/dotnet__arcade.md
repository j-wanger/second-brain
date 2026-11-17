---
repo: dotnet__arcade
url: https://github.com/dotnet/arcade
commit: c510e6320d2d5457102dce2ca300a005a965173d
studied: 2026-11-16
files_read: [AGENTS.md]
---
Shared build, test, signing and publishing infrastructure (MSBuild SDK, Helix test distribution) for .NET repositories; the only agent-facing content is an AGENTS.md.

## Items

### 1. instance: AGENTS.md states expected build/test durations and gives explicit `timeout` values so agents do not kill long builds with their default command timeouts, and tells them to trust the file before searching (unmeasured).
file: `AGENTS.md`
> **Always reference these instructions first and fallback to search or bash commands only when you encounter unexpected information that does not match the info here.**
file: `AGENTS.md`
> **NEVER CANCEL BUILDS OR TESTS** - they may take 90+ minutes. Always use appropriate timeouts.
file: `AGENTS.md`
> timeout 6000 ./build.sh --restore --build
> # Set timeout to 100+ minutes (6000 seconds) for build commands
