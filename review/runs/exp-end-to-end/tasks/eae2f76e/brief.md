This pi extension reads a writing-rule file at every session start and appends it to the session's system prompt. `buildBlock` must never crash or hang the host whatever sits at the path, reads at most `WRITING_INJECT_CAP + READ_MARGIN` bytes, caps the injected block at `WRITING_INJECT_CAP` characters, and refuses a file that is not valid UTF-8 with a cause that is written to the journal.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/extensions/nana-writing.ts` lines 44-149

```ts
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";
import * as fs from "node:fs";
import { fileURLToPath } from "node:url";
import { appendJournal, loadConfig } from "../lib/config.ts";
import { WRITING_INJECT_CAP } from "../lib/writing-config.mjs";

/** The shipped rule file — the default when no path is injected. */
export const RULE_PATH = fileURLToPath(new URL("../rules/nana-writing.md", import.meta.url));

export const HEADING = "## Writing for Jake (nana)";

/** chosen: the longest a UTF-8 sequence can be, so a read cut at exactly READ_MARGIN past the
 *  cap can still have its possibly-split trailing character trimmed and decoded cleanly. */
const READ_MARGIN = 4;

export interface BuildResult {
	block: string | null;
	cause: string | null;
}

/** A human description of what occupies `path`, for a refusal message — never throws. */
function describeKind(st: fs.Stats): string {
	if (st.isDirectory()) return "a directory";
	if (st.isFIFO()) return "a FIFO";
	if (st.isSocket()) return "a socket";
	if (st.isBlockDevice() || st.isCharacterDevice()) return "a device";
	return "not a regular file";
}

/**
 * Read at most `want` bytes of `fd`, looping on short reads (a regular file read can return
 * fewer bytes than requested). Bounded: this never allocates more than `want` bytes regardless
 * of the underlying file's size.
 */
function readBounded(fd: number, want: number): Buffer {
	const buf = Buffer.allocUnsafe(want);
	let total = 0;
	while (total < want) {
		const n = fs.readSync(fd, buf, total, want - total, total);
		if (n === 0) break; // EOF
		total += n;
	}
	return buf.subarray(0, total);
}

/** `full`, capped at WRITING_INJECT_CAP chars with the cut announced; `forceCut` is set when
 *  the SOURCE may hold more bytes than were read, so completeness can never be claimed. */
function capBlock(full: string, forceCut: boolean): BuildResult {
	if (!forceCut && full.length <= WRITING_INJECT_CAP) return { block: full, cause: null };
	const notice = `\n\n…(cut at ${WRITING_INJECT_CAP} chars)`;
	const keep = Math.max(0, WRITING_INJECT_CAP - notice.length);
	return { block: `${full.slice(0, keep)}${notice}`, cause: null };
}

/**
 * Read the rule file and build the injected block. `{ block: null, cause }` when the path is
 * missing, not a regular file, unreadable or not valid UTF-8 (R-752). Otherwise the block is
 * capped at WRITING_INJECT_CAP chars with the cut announced inside the text (R-753) — and the
 * read itself never exceeds WRITING_INJECT_CAP + READ_MARGIN bytes, whatever the file's actual
 * size, so neither a FIFO nor an oversized file can crash or hang the caller (astra r2 MUST 1).
 */
export function buildBlock(rulePath: string = RULE_PATH): BuildResult {
	let st: fs.Stats;
	try {
		st = fs.statSync(rulePath); // follows a symlink; a dangling one throws ENOENT, same as missing
	} catch (err) {
		return { block: null, cause: `unreadable (${(err as Error).message})` };
	}
	if (!st.isFile()) {
		return { block: null, cause: `not a regular file (${describeKind(st)})` };
	}
	const want = Math.min(st.size, WRITING_INJECT_CAP + READ_MARGIN);
	const sourceMayExceedWant = st.size > want;
	let fd: number;
	try {
		fd = fs.openSync(rulePath, "r");
	} catch (err) {
		return { block: null, cause: `unreadable (${(err as Error).message})` };
	}
	let bytes: Buffer;
	try {
		bytes = readBounded(fd, want);
	} catch (err) {
		return { block: null, cause: `unreadable (${(err as Error).message})` };
	} finally {
		fs.closeSync(fd);
	}
	try {
		const text = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
		return capBlock(`${HEADING}\n\n${text}`, sourceMayExceedWant);
	} catch {
		if (sourceMayExceedWant) {
			// our OWN read boundary, not the file, may have split a multi-byte character —
			// trim back up to READ_MARGIN bytes and retry once before calling the file invalid
			for (let back = 1; back <= READ_MARGIN && bytes.length - back > 0; back++) {
				try {
					const text = new TextDecoder("utf-8", { fatal: true }).decode(bytes.subarray(0, bytes.length - back));
					return capBlock(`${HEADING}\n\n${text}`, true);
				} catch {
					continue;
				}
			}
		}
		return { block: null, cause: "not valid UTF-8" };
	}
}
```
