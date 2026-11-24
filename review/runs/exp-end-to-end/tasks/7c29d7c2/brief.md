This is the part of a setup tool's read-only `doctor` command that diagnoses the agent runtime's hand-edited MCP configuration file (`mcp.json`, which defines the MCP servers the runtime connects to). Each finding becomes a row with a status and a detail string that doctor prints to the terminal; the code reports a missing file, read and parse failures, shape problems, and servers that lack an `exposure` key while codemode auto-enable is on. `isPlainObject` and `kindOf` are small helpers defined earlier in the same file.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-setup/lib/doctor.mjs` lines 502-559

```js
	// Read-only: nana-setup never writes mcp.json (the seat edits it by hand, architecture
	// ruling §3). WHERE it exists, a server with no `exposure` key defaults to pi's own
	// `codemode` exposure the moment it connects, unless `autoEnableCodemode` is `false`. The
	// same shape defence as the subagent config above (astra r1 MUST 2): a parsed value that is
	// not a usable object — top-level, or `mcpServers` itself — is a failure row, never a crash.
	let mcpCfgRaw;
	let mcpCfgReadErr;
	try {
		mcpCfgRaw = fs.readFileSync(layout.mcpConfig, "utf8");
	} catch (err) {
		mcpCfgReadErr = err;
	}
	if (mcpCfgReadErr?.code === "ENOENT") {
		add(NOTE, "pi mcp.json", `not present: ${layout.mcpConfig}`);
	} else if (mcpCfgReadErr) {
		add(FAIL, "pi mcp.json", `${layout.mcpConfig} exists but could not be read (${mcpCfgReadErr.message})`);
	} else {
		let mcpCfg;
		let parseErr;
		try {
			mcpCfg = JSON.parse(mcpCfgRaw);
		} catch (err) {
			parseErr = err;
		}
		if (parseErr) {
			add(FAIL, "pi mcp.json", `${layout.mcpConfig} is not valid JSON (${parseErr.message})`);
		} else if (!isPlainObject(mcpCfg)) {
			add(FAIL, "pi mcp.json", `${layout.mcpConfig} must hold a JSON object, not ${kindOf(mcpCfg)}`);
		} else if (mcpCfg.mcpServers !== undefined && !isPlainObject(mcpCfg.mcpServers)) {
			add(FAIL, "pi mcp.json", `${layout.mcpConfig}'s mcpServers must be an object, not ${kindOf(mcpCfg.mcpServers)}`);
		} else {
			const servers = mcpCfg.mcpServers ?? {};
			// Checked BEFORE exposure (astra r2 SHOULD 3): pi's own validateMcpServerConfig
			// rejects a non-object server entry outright ("server \"<name>\" must be an
			// object") — reporting it ✓ merely because it has no exposure problem would be
			// misleading next to the shape diagnostics above.
			const invalidServers = Object.keys(servers).filter((name) => !isPlainObject(servers[name]));
			if (invalidServers.length) {
				add(
					FAIL,
					"pi mcp.json",
					`server${invalidServers.length === 1 ? "" : "s"} ${invalidServers.join(", ")} must be an object (pi itself rejects a non-object server config) in ${layout.mcpConfig}`,
				);
			} else {
				const codemodeDefault = mcpCfg.autoEnableCodemode !== false;
				const unexposed = Object.keys(servers).filter((name) => servers[name].exposure === undefined);
				if (codemodeDefault && unexposed.length) {
					add(
						WARN,
						"pi mcp.json",
						`server${unexposed.length === 1 ? "" : "s"} ${unexposed.join(", ")} ${unexposed.length === 1 ? "has" : "have"} no \`exposure\` key while top-level \`autoEnableCodemode\` is not false — codemode will auto-enable on connect; set "exposure" on the server or "autoEnableCodemode": false beside mcpServers`,
					);
				} else {
					add(OK, "pi mcp.json", layout.mcpConfig);
				}
			}
		}
	}
```
