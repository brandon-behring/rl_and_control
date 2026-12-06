#!/usr/bin/env node
// check-roadmap-lines.mjs — each chapter's `roadmap_lines: [start, end]` must span its
// roadmap.md section exactly.
//
// A section is a `### ` heading line through the last non-blank line before the next
// heading of any level. For a spine chapter (`week: N` with a `### Week N:` heading) the
// range must be that week's section; for any other chapter (an elective) `start` must be
// a `### ` heading line and `end` must close that heading's section.
//
// Why a gate: every roadmap.md edit shifts the line numbers below it, and nothing caught
// it — the 2026-06-11 restructure left all 15 chapters 83 lines off (audit F11). Run with
// --fix to rewrite spine chapters in place; an elective that does not start on a heading
// cannot be inferred and stays an error.
//
// Exit 0 = clean (or fixed); exit 1 = at least one violation remains.

import { readFile, readdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');
const ROADMAP = path.join(REPO_ROOT, 'roadmap.md');
const CHAPTERS_DIR = path.join(REPO_ROOT, 'guides/web/src/content/chapters');
const FIX = process.argv.includes('--fix');

/** 1-based [start, end] of the section whose heading is at 0-based index i. */
function sectionAt(lines, i) {
    let next = lines.findIndex((l, j) => j > i && l.startsWith('#'));
    if (next === -1) next = lines.length;
    let end = next - 1;
    while (end > i && lines[end].trim() === '') end -= 1;
    return [i + 1, end + 1];
}

async function main() {
    const lines = (await readFile(ROADMAP, 'utf-8')).split('\n');
    const weekSection = new Map(); // week number -> [start, end]
    lines.forEach((l, i) => {
        const m = l.match(/^### Week (\d+):/);
        if (m) weekSection.set(Number(m[1]), sectionAt(lines, i));
    });
    if (weekSection.size === 0) {
        console.error('check-roadmap-lines: no "### Week N:" headings found in roadmap.md');
        process.exit(1);
    }

    const violations = [];
    let fixed = 0;
    let checked = 0;
    for (const entry of (await readdir(CHAPTERS_DIR)).sort()) {
        if (!entry.endsWith('.mdx')) continue;
        const file = path.join(CHAPTERS_DIR, entry);
        const text = await readFile(file, 'utf-8');
        const week = text.match(/^week:\s*(\d+)\s*$/m);
        const range = text.match(/^roadmap_lines:\s*\[\s*(\d+)\s*,\s*(\d+)\s*\]\s*$/m);
        if (!week || !range) {
            violations.push(`${entry}: frontmatter lacks week: or roadmap_lines: [start, end]`);
            continue;
        }
        checked += 1;
        const have = [Number(range[1]), Number(range[2])];
        let want = weekSection.get(Number(week[1]));
        if (!want) {
            // Elective: trust `start` only if it is a level-3 heading, then derive `end`.
            const i = have[0] - 1;
            if (!(lines[i] ?? '').startsWith('### ')) {
                violations.push(
                    `${entry}: week ${week[1]} has no "### Week ${week[1]}:" heading and ` +
                        `roadmap.md:${have[0]} is not a "### " heading (got: ${JSON.stringify(lines[i] ?? '<eof>')})`,
                );
                continue;
            }
            want = sectionAt(lines, i);
        }
        if (have[0] === want[0] && have[1] === want[1]) continue;
        if (FIX && weekSection.has(Number(week[1]))) {
            const updated = text.replace(range[0], `roadmap_lines: [${want[0]}, ${want[1]}]`);
            await writeFile(file, updated);
            fixed += 1;
            console.log(`check-roadmap-lines: fixed ${entry} [${have}] -> [${want}]`);
            continue;
        }
        violations.push(
            `${entry}: roadmap_lines [${have}] but its roadmap.md section is [${want}]` +
                (weekSection.has(Number(week[1])) ? ' (run with --fix)' : ''),
        );
    }

    if (violations.length > 0) {
        console.error(`check-roadmap-lines: ${violations.length} violation(s)`);
        for (const v of violations) console.error(`  ${v}`);
        process.exit(1);
    }
    console.log(
        `check-roadmap-lines: ok (${checked} chapters, ${weekSection.size} roadmap weeks` +
            (fixed ? `, ${fixed} fixed` : '') +
            ')',
    );
}

main().catch((err) => {
    console.error(`check-roadmap-lines: ${err.stack ?? err}`);
    process.exit(1);
});
