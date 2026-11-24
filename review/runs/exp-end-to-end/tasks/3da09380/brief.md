This is the core of a prose checker that scans Markdown reports and handoff notes for over-long sentences, banned words and similar findings. `extractBlocks` decides which physical lines are prose (and so get checked) and which are code or structure that every check skips; the suite also runs it over the project's own handoff file.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/writing-check.mjs` lines 13-78

```js
import { BANNED_WORDS, IDENTIFIER_CODE_SPAN, IDENTIFIER_PATH, MIN_SENTENCE_WORDS, PASSIVE, PASSIVE_EXCEPTIONS, SENTENCE_CAP, VERDICT_WORDS } from "./writing-config.mjs";

const URL_RE = /https?:\/\/\S+/g;
/** A sentence ends at ., ! or ?, optionally followed by a closing quote or bracket, then
 *  whitespace or the end (Amendment 1 §A2 rule 6). */
const SENTENCE_END = /[.!?](?=["'’”)\]]*(?:\s|$))/g;
const FENCE_RE = /^\s{0,3}(`{3,}|~{3,})/;
const HEADING_RE = /^\s{0,3}#{1,6}(?:\s|$)/;
const TABLE_ROW_RE = /^\s{0,3}\|/;
const LIST_RE = /^\s{0,3}(?:[-*+]|\d+[.)])\s+(.*)$/;
const BLANK_RE = /^\s*$/;

/** Mask every code span / URL with same-length filler so a period inside one never splits a
 *  sentence — the one simplification the design accepts. Known limit (recorded in the pack
 *  README, not fixed): "e.g." and "vs." still split early — no abbreviation engine. */
function mask(s) {
	return s.replace(IDENTIFIER_CODE_SPAN, (m) => "#".repeat(m.length)).replace(URL_RE, (m) => "#".repeat(m.length));
}

const words = (s) => s.split(/\s+/).filter(Boolean);
const escapeRegExp = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

/**
 * Markdown-aware block extraction (Amendment 1 §A2, rules 1-5). Returns:
 *  - proseBlocks: paragraphs and list items, soft-wrap joined within a block, each segment
 *    carrying the physical line it came from. Headings, table rows and fenced lines never
 *    become a prose block.
 *  - bannedLines: every physical line the banned-word scan reads — every line NOT inside a
 *    fence (fenced lines are skipped by every check; a heading or table row is still read).
 * A fence toggles on a line of 3+ backticks or tildes (optional up-to-3-space indent).
 */
export function extractBlocks(text) {
	const lines = text.split(/\r\n|\r|\n/);
	const proseBlocks = [];
	const bannedLines = [];
	let fenced = false;
	let current = null; // { segments: [{ line, text }] }
	const flush = () => {
		if (current && current.segments.length) proseBlocks.push(current);
		current = null;
	};
	lines.forEach((raw, i) => {
		const lineNo = i + 1;
		if (FENCE_RE.test(raw)) {
			fenced = !fenced;
			flush();
			return;
		}
		if (fenced) return; // every check skips fenced lines, banned included
		bannedLines.push({ line: lineNo, text: raw });
		if (BLANK_RE.test(raw) || HEADING_RE.test(raw) || TABLE_ROW_RE.test(raw)) {
			flush();
			return;
		}
		const list = LIST_RE.exec(raw);
		if (list) {
			flush();
			current = { segments: [{ line: lineNo, text: list[1].trim() }] };
			return;
		}
		if (!current) current = { segments: [] };
		current.segments.push({ line: lineNo, text: raw.trim() });
	});
	flush();
	return { proseBlocks, bannedLines };
}
```
