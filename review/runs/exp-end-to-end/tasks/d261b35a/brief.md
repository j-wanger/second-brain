This code backs a Claude Code PreToolUse hook that guards deletions run by subagents and workflow agents. `rmOutsideTargets` is called with a Bash command already split into segments (plus a `segmentable` flag from the splitter) and, in strict mode, reports every deletion (`rm`, `rmdir`, `unlink`, `find -delete`, `git clean`) whose target lies outside the agent's working folder or cannot be resolved; the hook denies each reported segment and the agent must ask the main session to run it. The same function serves a non-strict mode for another runtime.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/gate-rm-outside.ts` lines 50-64

```ts
const REDIRECTION = /(?:\d+)?(?:&>|>&|>>?|<<?)\s*(?:&?\d+|"(?:\\.|[^"])*"|'[^']*'|[^\s;&|]+)/g;
const DYNAMIC = /[*?\[\]{}$`]/;

function shellWords(text: string): string[] {
	const protectedBraces = withoutRedirections(text).replace(/\{[^{}\s]+\}/g, (word) => word.replaceAll("{", "").replaceAll("}", ""));
	return tokens(protectedBraces, true).map((word) => word.replaceAll("", "{").replaceAll("", "}"));
}

function withoutRedirections(text: string): string {
	return text.replace(REDIRECTION, "");
}

function strictWithin(parent: string, child: string): boolean {
	return child !== parent && within(parent, child);
}
```

`packages/nana-pack/lib/gate-rm-outside.ts` lines 116-273

```ts
type Folder = { typed: string; real: string };
type Placed = { full: string; compared: string };

/** Canonicalize the target's parent but not its last part, so a final link is judged where it sits. */
function placedTarget(target: string, folder: Folder, home: string, powershell: boolean, platform?: NodeJS.Platform, env?: NodeJS.ProcessEnv): Placed | null {
	const translated = powershell || platform === undefined || env === undefined ? target : gitBashPath(target, { platform, env });
	const expanded = homeExpanded(translated, home, powershell);
	if (expanded === null) return null;
	const spelling = powershell ? expanded.replaceAll("\\", path.sep) : expanded;
	const full = path.resolve(folder.typed, spelling);
	const parsed = path.parse(full);
	const relativeParts = full.slice(parsed.root.length).split(path.sep).filter(Boolean);
	const dynamicAt = relativeParts.findIndex((part) => DYNAMIC.test(part));
	if (dynamicAt >= 0) {
		const literal = path.join(parsed.root, ...relativeParts.slice(0, dynamicAt));
		return { full, compared: path.resolve(realPath(literal), ...relativeParts.slice(dynamicAt)) };
	}
	return { full, compared: path.join(realPath(path.dirname(full)), path.basename(full)) };
}

function cdFolder(args: string[], home: string): string | null {
	if (args.includes("-") && !args.some((word) => !word.startsWith("-"))) return null;
	return args.find((word) => !word.startsWith("-")) ?? home;
}

/**
 * Return each segment whose first readable rm target lies outside both the canonical cwd and every
 * canonical accepted temp root. Segment processing is ordered so a preceding cd can move the base.
 * Strict mode (Claude agents) accepts no temp roots, includes rmdir/unlink/find -delete/git clean,
 * and reports unresolved targets; uncertain cd outcomes retain both possible bases.
 */
export function rmOutsideTargets(
	segments: Segment[],
	cwd: string,
	tool: string,
	{ home, tempRoots, segmentable, platform, env, strict = false }: { home: string; tempRoots: string[]; segmentable: boolean; platform?: NodeJS.Platform; env?: NodeJS.ProcessEnv; strict?: boolean },
): Map<Segment, string> {
	const hits = new Map<Segment, string>();
	try {
		const powershell = tool === "powershell";
		const cwdReal = realPath(cwd);
		const roots = [cwdReal, ...(strict ? [] : tempRoots.map((root) => realPath(root)))];
		let folders: Folder[] = [{ typed: path.resolve(cwd), real: cwdReal }];

		for (const segment of segments) {
			try {
				const words = shellWords(segment.text);
				const index = commandIndex(words, true);
				const command = base(words[index] ?? "");
				const args = words.slice(index + 1);
				const cdWords = powershell ? PS_CD_WORDS : CD_WORDS;

				const deletion = ["rm", "rmdir", "unlink"].includes(command) ||
					(command === "find" && args.includes("-delete")) ||
					(command === "git" && (args[0] === "clean" || (args[0]?.startsWith("-") && args.includes("clean"))));
				if (strict && !segmentable) {
					// Strict callers cannot determine runtime input to xargs or a nested shell.
					// Use the existing detection tokenizer, not a second shell parser.
					const flat = tokens(segment.text);
					const flatIndex = commandIndex(flat, true);
					const flatCommand = base(flat[flatIndex] ?? "");
					const indirect = flat.slice(0, flatIndex).some((word) => /^(?:xargs|sh|bash|zsh|dash|ksh|fish|eval)$/.test(base(word)));
					const indirectDeletion = indirect && flat.some((word, i) => ["rm", "rmdir", "unlink"].includes(base(word)) ||
						(base(word) === "find" && flat.slice(i + 1).includes("-delete")) ||
						(base(word) === "git" && flat.slice(i + 1).includes("clean")));
					const nestedDeletion = ["rm", "rmdir", "unlink"].includes(flatCommand) ||
						(flatCommand === "find" && flat.includes("-delete")) ||
						(flatCommand === "git" && flat[flatIndex + 1] === "clean");
					if (deletion || nestedDeletion || indirectDeletion) {
						hits.set(segment, `unresolved deletion: ${segment.text}`);
						continue;
					}
				}

				if (POP_WORDS.has(command)) {
					folders = [];
					continue;
				}
				if (cdWords.has(command)) {
					const rawTyped = cdFolder(args, home);
					const typed = rawTyped !== null && !powershell && platform !== undefined && env !== undefined ? gitBashPath(rawTyped, { platform, env }) : rawTyped;
					if (typed === null || typed.startsWith("$") || typed.startsWith("`") || /^~[^/\\]/.test(typed) || (strict && (DYNAMIC.test(typed) || typed.split(/[/\\]/).includes("..")))) {
						folders = [];
						continue;
					}
					const next: Folder[] = [];
					const sourceFolders = path.isAbsolute(typed) || typed.startsWith("~") ? [{ typed: path.resolve(cwd), real: cwdReal }] : folders;
					for (const folder of sourceFolders) {
						const expanded = homeExpanded(typed, home, powershell);
						if (expanded !== null) {
							const nextTyped = path.resolve(folder.typed, powershell ? expanded.replaceAll("\\", path.sep) : expanded);
							next.push({ typed: nextTyped, real: realPath(nextTyped) });
						}
					}
					folders = segmentable && !strict ? next : [...folders, ...next].filter((folder, i, all) => all.findIndex((other) => other.real === folder.real) === i);
					continue;
				}

				if (strict ? !deletion : ((powershell && !PS_REMOVE.has(command)) || (!powershell && command !== "rm"))) continue;
				let targets = powershell ? powershellTargets(args) : bashTargets(args);
				if (strict && command === "find") {
					// Predicates select within the roots; -L could traverse a link outside them.
					if (args.some((word) => ["-L", "-follow", "-files0-from", "-f", "-D"].includes(word) || /^-O/.test(word))) {
						hits.set(segment, `unresolved deletion: ${segment.text}`); continue;
					}
					let start = 0;
					while (["-H", "-P", "--"].includes(args[start])) start++;
					const rootsAndExpression = args.slice(start);
					const end = rootsAndExpression.findIndex((word) => /^[-(!]/.test(word));
					targets = rootsAndExpression.slice(0, end < 0 ? rootsAndExpression.length : end);
					if (!targets.length) targets = ["."];
				}
				if (strict && command === "git") {
					// Git global options can move the worktree or run arbitrary aliases.
					if (args[0] !== "clean" || args.slice(1).some((word) => /^-(?:e|C|c)|^--(?:exclude|git-dir|work-tree)/.test(word))) {
						hits.set(segment, `unresolved deletion: ${segment.text}`); continue;
					}
					targets = bashTargets(args.slice(1));
					if (!targets.length) targets = ["."];
				}
				if (strict && !targets.length) { hits.set(segment, `unresolved deletion: ${segment.text}`); continue; }
				for (const target of targets) {
					// No expansion guesses. Parent steps can traverse a link before normalization;
					// git pathspec magic and rmdir -p can delete beyond the literal target too.
					if (strict && platform === "win32" && /^\/(?!\/)/.test(target) && gitBashPath(target, { platform, env }) === target) {
						hits.set(segment, `unresolved shell root: ${target}`); break;
					}
					if (strict && (DYNAMIC.test(target) || target.startsWith(":") || target.split(/[/\\]/).includes("..") ||
						(command === "rmdir" && args.some((arg) => arg === "--parents" || /^-[^-]*p/.test(arg))))) {
						hits.set(segment, `unresolved target: ${target}`); break;
					}
					const absoluteLike = path.isAbsolute(powershell ? target.replaceAll("\\", path.sep) : target) || target.startsWith("~") || target.startsWith("$HOME") || target.startsWith("${HOME}") || (powershell && target.toLowerCase().startsWith("$env:"));
					const bases = absoluteLike ? [{ typed: path.resolve(cwd), real: cwdReal }] : folders;
					if (strict && !bases.length) { hits.set(segment, `unresolved target: ${target}`); break; }
					for (const folder of bases) {
						const placed = placedTarget(target, folder, home, powershell, platform, env);
						if (strict && placed === null) { hits.set(segment, `unresolved target: ${target}`); break; }
						// Strict mode also follows the final link conservatively (including a trailing slash).
						const compared = strict && placed ? realPath(placed.full) : placed?.compared;
						const contains = strict ? within : strictWithin;
						if (placed !== null && compared !== undefined && roots.every((root) => !contains(root, compared))) {
							hits.set(segment, placed.full);
							break;
						}
					}
					if (hits.has(segment)) break;
				}
			} catch (error) {
				if (strict) throw error;
				hits.set(segment, path.resolve(cwd, segment.text));
			}
		}
	} catch (error) {
		if (strict) throw error;
		for (const segment of segments) hits.set(segment, path.resolve(cwd || ".", segment.text));
	}
	return hits;
}
```
