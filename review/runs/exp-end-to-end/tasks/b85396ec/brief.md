A command gate inspects every bash and PowerShell command that an agent session runs. When `NANA_ROLE` is `worker` (builder) or `reviewer`, a credential floor refuses commands that read stored credentials, before and regardless of the user's `allowPatterns`. Each command segment is tokenized, the command word is located past wrappers by `commandIndex` and normalized by `base` (not shown), and the joined words are tested against `CREDENTIAL_PATTERNS`. Ordinary git use such as `git config --get credential.helper`, `git credential-cache exit` or `git credential-store erase` must stay allowed.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/credential-gate-config.mjs`, lines 1-23

```js
/**
 * @module packages/nana-pack/lib/credential-gate-config.mjs
 * @purpose Seal the direct credential and GitHub API command floor patterns.
 * @inputs none
 * @outputs Credential command regex sources, applied to a normalized command word and preserved argument words.
 * @effects none
 * @errors none
 */
// contract: plan revision 2 O3, R-3667. Anchoring at the executable keeps quoted
// documentation mentions out; command segmentation and wrapper handling stay shared.
export const CREDENTIAL_PATTERNS = Object.freeze([
  String.raw`^git(?:\s+(?:-c|-C|--git-dir|--work-tree|--namespace)\s+\S+|\s+-\S+)*\s+credential\s+(?:fill|get|approve|reject)(?:\s|$)`,
  String.raw`^git(?:\s+(?:-c|-C|--git-dir|--work-tree|--namespace)\s+\S+|\s+-\S+)*\s+credential-(?:manager(?:-core)?|osxkeychain|store|wincred)\s+get(?:\s|$)`,
  String.raw`^git-credential-(?:manager(?:-core)?|osxkeychain|store|wincred)\s+get(?:\s|$)`,
  String.raw`^gh\s+auth\s+token(?:\s|$)`,
  String.raw`^gh\s+auth\s+status\s+(?:\S+\s+)*--show-token(?:\s|$)`,
  String.raw`^git\s+credential-store\s+--file\s+\S+\s+get(?:\s|$)`,
  String.raw`^git\s+credential-cache\s+get(?:\s|$)`,
  String.raw`^gh\s+auth\s+status\s+(?:\S+\s+)*-t(?:\s|$)`,
  String.raw`^security\s+find-(?:generic|internet)-password(?:\s|$)`,
  String.raw`^(?:cmdkey\s+/list(?:\s|$)|vaultcmd(?:\s|$)|get-storedcredential(?:\s|$))`,
  String.raw`^(?:curl|wget|invoke-restmethod|invoke-webrequest|irm|iwr)\s+.*(?:https?://)api\.github\.com(?=[:/?#\s]|$)`,
]);
```

`packages/nana-pack/extensions/nana-gate.ts`, lines 139-156

```ts
function commandHit(command: string, gate: Policy, cwd: string, tool: string): Hit {
	const policy = commandPolicyHit(command, cwd);
	if (policy) return { label: "policy file", reason: `${policy} (floor)` };
	const split = splitCommand(command);
	const segments = split.segments;
	const segmentable = split.segmentable && command.length <= MAX_SUBJECT;
	const detection = segmentable ? [] : detectionSegments(command);
	const det = [...segments, ...detection];
	// Credential refusals precede allowPatterns, like the existing destructive floor.
	if (process.env.NANA_ROLE === "worker" || process.env.NANA_ROLE === "reviewer") {
		for (const segment of det) {
			const words = tokens(segment.text, true);
			const index = commandIndex(words, true);
			const commandWords = [base(words[index] ?? ""), ...words.slice(index + 1)].join(" ");
			if (credentialPatterns.some((pattern: RegExp) => pattern.test(commandWords)))
				return { label: "credential rule", reason: "credential rule (floor): builder and reviewer credential access" };
		}
	}
```
