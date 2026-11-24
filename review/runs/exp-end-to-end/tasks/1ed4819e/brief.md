This is part of a developer-toolkit installer that merges its hook entries into a user's Claude Code `settings.json`. Users may hand-edit that file, so install and uninstall must decide which existing entries the installer owns. `mergeRepoHooks` repairs installer entries whose target is missing or points outside the checkout (and, on POSIX, entries that name the checkout through a different path spelling); `removeInstallerHooks` is the uninstall counterpart. `installerKnowledgeTarget(command)` (not shown) parses a command of the form `NODE_NO_WARNINGS=1 node '<path>' hook` and returns `<path>` or null; `realPath(p, {mustExist})` resolves symlinks.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-setup/lib/settings.mjs` lines 310-361

```js
function canonical(value) {
	if (Array.isArray(value)) return value.map(canonical);
	if (value && typeof value === "object") return Object.fromEntries(Object.keys(value).sort().map((key) => [key, canonical(value[key])]));
	return value;
}

function respelledKnowledgeEntry(entry, wanted) {
	if (wanted.marker !== "nana-knowledge.ts hook" || !entry || typeof entry !== "object" || Object.hasOwn(entry, "args")) return false;
	const target = installerKnowledgeTarget(entry.command);
	const wantedTarget = installerKnowledgeTarget(wanted.entry.command);
	if (!target || !wantedTarget || entry.command === wanted.entry.command) return false;
	if (JSON.stringify(canonical({ ...entry, command: wanted.entry.command })) !== JSON.stringify(canonical(wanted.entry))) return false;
	try {
		return realPath(target, { mustExist: true }) === realPath(wantedTarget, { mustExist: true });
	} catch {
		return false;
	}
}

/** Remove exact desired hook entries and same-file knowledge respellings, preserving all unrelated structure.
 *  `platform` only forwards to desiredHooks: uninstall itself refuses on win32 before this ever
 *  runs there (uninstall.mjs), so this pure case exists for a function that is already tested. */
export function removeInstallerHooks(settings, { hooksDir, repoRoot, platform } = {}) {
	const wanted = desiredHooks({ hooksDir, repoRoot, platform });
	const removed = [];
	const hooks = settings?.hooks;
	if (!hooks || typeof hooks !== "object" || Array.isArray(hooks)) return removed;
	for (const [event, groups] of Object.entries(hooks)) {
		if (!Array.isArray(groups)) continue;
		let emptiedByRemoval = false;
		for (let gi = groups.length - 1; gi >= 0; gi--) {
			const group = groups[gi];
			if (!Array.isArray(group?.hooks) || group.hooks.length === 0) continue;
			const matching = wanted.filter((item) => item.event === event && (item.matcher === undefined ? group.matcher === undefined : group.matcher === item.matcher));
			if (!matching.length) continue;
			const oldLength = group.hooks.length;
			group.hooks = group.hooks.filter((entry) => {
				const index = matching.findIndex((item) => JSON.stringify(canonical(item.entry)) === JSON.stringify(canonical(entry)) || respelledKnowledgeEntry(entry, item));
				if (index < 0) return true;
				removed.push(matching[index].label);
				return false;
			});
			if (oldLength > 0 && group.hooks.length === 0) {
				groups.splice(gi, 1);
				emptiedByRemoval = true;
			}
		}
		if (groups.length === 0 && emptiedByRemoval) delete hooks[event];
	}
	if (Object.keys(hooks).length === 0 && removed.length > 0) delete settings.hooks;
	return removed;
}
```

`packages/nana-setup/lib/settings.mjs` lines 458-557

```js
/**
 * Replace every stale or (on win32) wrongly-shaped repo-anchored entry in place, returning
 * { [label]: { found, replaced } } for each one R-1056 names: the knowledge pull on every
 * platform, and all six entries on win32.
 *
 * It scans entries under that entry's event; where the entry has a matcher, it scans only groups
 * with that matcher, otherwise every group (as the knowledge scan always has). The timeout gate
 * stays (an entry must carry `timeout: 5` to be read as ours at all) — a hand-written entry that
 * happens to share a script name but carries its own timeout is never touched. A match is
 * replaced when its target is missing or outside the checkout (R-1056); on win32 it is ALSO
 * replaced when it resolves fine but its form is not exec form (R-1059), because a form upgrade
 * is still owed even to an entry that already works. A POSIX replacement changes `command` only,
 * so the replaced object stays byte-identical in shape to today's; a win32 replacement sets
 * `command: "node"` and `args`. Every other key the entry carried is kept, exactly as today.
 */
export function mergeRepoHooks(settings, { repoRoot, wanted, platform }) {
	const win32 = platform === "win32";
	const repoAnchored = wanted.filter((w) => win32 || w.marker === "nana-knowledge.ts hook");
	const result = {};
	for (const w of repoAnchored) {
		const groups = settings?.hooks?.[w.event];
		let movedVerifier = false;
		if (win32 && w.matcher === WIN_VERIFIER_MATCHER && Array.isArray(groups)) {
			const alreadyAtWinMatcher = groups.some((group) => group?.matcher === WIN_VERIFIER_MATCHER && Array.isArray(group.hooks) && group.hooks.some((hook) => hook?.timeout === 5 && installerTarget(hook, w, platform)));
			let moved;
			for (let gi = groups.length - 1; gi >= 0; gi--) {
				const group = groups[gi];
				if (group?.matcher !== POSIX_VERIFIER_MATCHER || !Array.isArray(group.hooks)) continue;
				let removedFromGroup = false;
				for (let i = group.hooks.length - 1; i >= 0; i--) {
					const hook = group.hooks[i];
					if (hook?.timeout !== 5 || !installerTarget(hook, w, platform)) continue;
					const [removed] = group.hooks.splice(i, 1);
					moved ??= removed;
					movedVerifier = true;
					removedFromGroup = true;
				}
				if (removedFromGroup && group.hooks.length === 0) groups.splice(gi, 1);
			}
			if (movedVerifier && !alreadyAtWinMatcher) {
				let targetGroup = groups.find((group) => group?.matcher === WIN_VERIFIER_MATCHER && Array.isArray(group.hooks));
				if (!targetGroup) {
					targetGroup = { matcher: WIN_VERIFIER_MATCHER, hooks: [] };
					groups.push(targetGroup);
				}
				targetGroup.hooks.push({ ...moved, command: w.entry.command, args: w.entry.args });
			}
		}
		const found = [];
		if (Array.isArray(groups)) {
			for (const group of groups) {
				// A row with no required matcher scans EVERY group — main's own knowledge scan
				// always has (CHANGE §3 "otherwise every group") — not only matcher-less ones; the
				// ternary this replaced skipped matcher-scoped groups entirely, so an
				// installer-shaped stale entry living under one (e.g. a foreign `matcher: "*"`
				// group) was never found and got a duplicate appended beside it (final review r1
				// sol MUST 2, astra MUST 2).
				const matcherOk = w.matcher === undefined || group?.matcher === w.matcher;
				if (!matcherOk || !Array.isArray(group?.hooks)) continue;
				for (let i = 0; i < group.hooks.length; i++) {
					const hook = group.hooks[i];
					if (hook?.timeout !== 5) continue;
					const match = installerTarget(hook, w, platform);
					if (!match) continue;
					// installerTarget already guarantees match.target is absolute, by the
					// form-appropriate rule (win32.isAbsolute for the two win32-only forms) —
					// nothing left to re-check here but whether it resolves into the checkout.
					let healthy = false;
					try {
						// The JS lookup keeps a typed letter case, drive letter and 8.3 name, so a win32
						// exec entry written through another spelling reads unhealthy and gets its one-time
						// rewrite; on POSIX the same-file rule does that, a linked spelling included.
						const real = fs.realpathSync(match.target);
						const root = fs.realpathSync(repoRoot);
						healthy = real === root || real.startsWith(root + path.sep);
					} catch { /* missing target */ }
					let sameFile = false;
					if (match.form === "posix" && hook.command !== w.entry.command) {
						const wantedTarget = installerKnowledgeTarget(w.entry.command);
						try {
							sameFile = wantedTarget !== null && realPath(match.target, { mustExist: true }) === realPath(wantedTarget, { mustExist: true });
						} catch { /* missing target */ }
					}
					found.push({ group, index: i, healthy, form: match.form, sameFile });
				}
			}
		}
		let replaced = movedVerifier;
		for (const item of found) {
			if (item.healthy && (!win32 || item.form === "win32-exec") && !item.sameFile) continue;
			const current = item.group.hooks[item.index];
			item.group.hooks[item.index] = win32
				? { ...current, command: w.entry.command, args: w.entry.args }
				: { ...current, command: w.entry.command };
			replaced = true;
		}
		result[w.label] = { found: found.length > 0, replaced };
	}
	return result;
}
```
