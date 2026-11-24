This is part of `doctor`, a read-only diagnostic command of a developer-environment installer. It inspects the user's Claude Code settings, pi agent configuration, MCP server configuration and a local knowledge index, and prints one pass/fail row with a detail string per item to the terminal, where it may be pasted into issues or logs.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-setup/lib/doctor.mjs` lines 401-505

```js
	let settings = null;
	let parseError = null;
	try {
		const raw = fs.readFileSync(layout.claudeSettings, "utf8");
		settings = raw.trim() === "" ? {} : JSON.parse(raw);
	} catch (err) {
		parseError = err.code === "ENOENT" ? "missing" : `unreadable (${err.message})`;
	}
	// Active settings rows check presence and, on win32, checkout targets.
	// Retired knowledge wiring is reported separately below, never as a missing active hook.
	for (const row of hookSettingsRows(layout, settings, parseError)) add(row.ok ? OK : FAIL, row.label, row.detail);
	// R-1060: stated, not checked — a probe of `claude --version` brings back the Windows launch
	// problem pi-cmd-launch solved for pi, which is not worth it for a floor the owner already exceeds.
	if (win) add(NOTE, "Claude Code hooks floor", `need Claude Code ${CLAUDE_CODE_EXEC_FLOOR} or later (not checked here — \`claude --version\` is never run)`);
	const settingsLock = settingsLockPath(layout.claudeSettings);
	const settingsLockStat = lstatSafe(settingsLock);
	if (!settingsLockStat) add(OK, "settings lock", "no leftover lock");
	else {
		const commands = removalCommands(settingsLock, platform());
		const fix = commands.length === 1
			? commands[0].command
			: `in ${commands[0].shell}: ${commands[0].command} — or in ${commands[1].shell}: ${commands[1].command}`;
		add(FAIL, "settings lock", `${settingsLock} is left over (${lockHolder(settingsLock)}) — install will not run until it is removed; if no nana-setup is running, remove it: ${fix}`);
	}
	for (const { event, command } of [...retiredHookCommands(settings), ...retiredRuntimeCommands(settings)])
		add(FAIL, `settings ${event} retired hook`, /nana-knowledge\.ts|verifier-pipe\.mjs/.test(command) || event === 'SessionEnd'
			? `retired hook still wired: ${command} — run \`nana-setup install\``
			: `retired bash hook still wired: ${command}`);

	// --- two-tier auto-memory ---
	const idx = path.join(layout.sharedMemoryDir, "MEMORY.md");
	add(fs.existsSync(idx) ? OK : FAIL, "shared memory index", idx, "shared memory MEMORY.md");
	const project = path.resolve(opts.projectDir || process.cwd());
	const state = sharedLinkState(layout.projectsDir, project, layout.sharedMemoryDir);
	add(
		state === "linked" ? OK : NOTE,
		"this project's shared link",
		state === "linked" ? project : `${state} for ${project} — the SessionStart hook creates it on the next session`,
	);
	const memoryState = memoryLinkState(layout.sharedMemoryDir, projectMemoryDir(layout.projectsDir, project));
	const issues = memoryState.issues.length
		? `${memoryState.issues.slice(0, MEMORY_LINK_ISSUE_LIMIT).join("; ")}${memoryState.issues.length > MEMORY_LINK_ISSUE_LIMIT ? `; … ${memoryState.issues.length - MEMORY_LINK_ISSUE_LIMIT} more` : ""}`
		: memoryState.danglingCount ? "no cross-tier or ambiguous wiki links" : "all wiki links resolve within permitted memory tiers";
	const dangling = memoryState.danglingCount ? `· ${memoryState.danglingCount} links name memories not written yet` : "";
	add(memoryState.ok ? OK : WARN, "memory links", [issues, dangling].filter(Boolean).join(" "));

	// --- pi user config ---
	// Checked where the PACK reads it: layout.piHome is nana-pack's own active-agent-dir resolver
	// (lib/paths.mjs) unless a flag overrode it, so the default objective below resolves there too.
	add(NOTE, "pi agent dir", `${layout.piHome} (${layout.piHomeSource})`);
	if (layout.piHomeCwdRelative)
		add(WARN, "pi agent dir is cwd-specific", `PI_CODING_AGENT_DIR is relative, resolved against ${layout.piHomeCwdRelative}; pi started in another folder reads a different dir — pass --pi-home <absolute dir> or set an absolute value`);
	const stranded = path.join(layout.base, ".pi", "agent", "nana-pack.json");
	if (layout.piHomeSource === "PI_CODING_AGENT_DIR" && path.resolve(stranded) !== path.resolve(layout.piPackConfig) && fs.existsSync(stranded))
		add(NOTE, "pi default-dir nana-pack.json", `${stranded} exists but is NOT read (PI_CODING_AGENT_DIR is set)`);
	const configState = piPackConfigState(layout.piPackConfig);
	const cfg = configState.cfg;
	add(cfg ? OK : FAIL, "pi nana-pack.json", cfg ? layout.piPackConfig : configState.parseDetail ?? `missing or unparseable: ${layout.piPackConfig}`);
	const pf = projectFileState(cfg?.objective?.projectFile);
	add(pf.status, "pi objective.projectFile", pf.detail);
	const rawObjectivePath = cfg?.objective?.path;
	if (rawObjectivePath !== undefined && rawObjectivePath !== null && typeof rawObjectivePath !== "string") {
		const shown = JSON.stringify(rawObjectivePath)?.slice(0, 120) ?? String(rawObjectivePath);
		add(FAIL, "pi objective.path", `${shown} is invalid (expected a path string or null) — the producer ignores it and uses ${layout.piObjective}; set objective.path in ${layout.piPackConfig} to a path string, or null for the default`);
	}
	const objective = objectiveTarget(layout, cfg);
	add(fs.existsSync(objective) ? OK : FAIL, "pi objective file", objective, "pi nana-objective.md");
	add(linkOk(layout.piRulings, ruleSource(RULINGS_FILE)) ? OK : FAIL, "pi nana-rulings.md", `-> ${ruleSource(RULINGS_FILE)}`);
	const seatGuideSource = ruleSource(SEAT_GUIDE_FILE);
	add(linkOk(layout.piSeatGuide, seatGuideSource) ? OK : FAIL, "pi nana-seat.md", `-> ${seatGuideSource}`);
	const projectDir = path.resolve(opts.projectDir || process.cwd());
	if (fs.existsSync(path.join(projectDir, ".pi", "nana-pack.json"))) {
		let vouched = false;
		try {
			const { trustRecord } = require(path.join(repoRoot, "packages", "nana-pack", "lib", "objective.ts"));
			vouched = trustRecord(projectDir, layout.piHome).vouched;
		} catch { /* an unreadable trust store is not affirmative */ }
		add(vouched ? OK : WARN, "project trust", vouched ? `affirmative trust for ${projectDir}` : `project config has no affirmative trust — run nana-setup trust ${projectDir}`);
	}

	// Read-only: MCP config is secret; never echo a parser's file-byte excerpt.
	try {
		const mcpCfg = parseJsonText(fs.readFileSync(layout.mcpConfig, "utf8"));
		const servers = mcpCfg?.mcpServers;
		if (!mcpCfg || typeof mcpCfg !== "object" || Array.isArray(mcpCfg) ||
			(servers !== undefined && (!servers || typeof servers !== "object" || Array.isArray(servers)))) {
			add(FAIL, "pi mcp.json", `${layout.mcpConfig} must hold an object with mcpServers absent or an object`);
		} else {
			const unexposed = Object.keys(servers ?? {}).filter((name) => servers[name]?.exposure === undefined);
			add(mcpCfg.autoEnableCodemode !== false && unexposed.length ? WARN : OK, "pi mcp.json",
				mcpCfg.autoEnableCodemode !== false && unexposed.length
					? `server${unexposed.length === 1 ? "" : "s"} ${unexposed.join(", ")} ${unexposed.length === 1 ? "has" : "have"} no \`exposure\` key while top-level \`autoEnableCodemode\` is not false — codemode will auto-enable on connect; set "exposure" on the server or "autoEnableCodemode": false beside mcpServers`
					: layout.mcpConfig);
		}
	} catch (error) {
		add(error.code === "ENOENT" ? NOTE : FAIL, "pi mcp.json", error.code === "ENOENT"
			? `not present: ${layout.mcpConfig}` : configFailureDetail(layout.mcpConfig, jsonParseFailure(error)));
	}

	// --- knowledge pull ---
	const db = path.join(layout.knowledgeHome, "index.db");
	const index = knowledgeIndexState(db);
	add(index.ok ? OK : FAIL, "knowledge index", `${db} — ${index.detail}`);
	const sources = knowledgeSourcesState(path.join(layout.knowledgeHome, "sources.json"));
	add(sources.status, "knowledge sources", sources.detail);
```
