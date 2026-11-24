---
repo: cyrusagents__cyrus
lens: removal
---
## Items

### finding: Dropped registering browser-extension MCP tools in every agent session; in cloud sessions they could never connect, always failed, and agents looped on a misdiagnosis instead of falling back. The flag and its guidance hooks were removed (the case to avoid)
file: `CHANGELOG.md`
> - **Claude-in-Chrome browser integration is no longer enabled for agent sessions.** Cyrus previously passed `--chrome` to every Claude runner session, which registered the `mcp__claude-in-chrome__*` MCP tools. In cloud-runtime sessions there is no path from the worker to the user's local Chrome extension, so those tools always failed with "Browser extension is not connected" — leading agents to loop on a misdiagnosis instead of falling back. The flag and the associated screenshot/GIF upload-guidance hooks have been removed.
limits: none stated (cloud-runtime sessions only; one reported issue, PRO-9)
