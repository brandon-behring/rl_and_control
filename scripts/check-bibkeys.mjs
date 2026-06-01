#!/usr/bin/env node
// check-bibkeys.mjs — validate guides/web/bibliography.bib + chapter citations.
//
// Two checks:
//   1. Every bibkey in bibliography.bib matches <firstauthor><year><firstword>
//      (regex ^[a-z]+\d{4}[a-z][a-z0-9]*$).
//   2. Every <Cite key="..."> in guides/web/src/content/chapters/*.mdx resolves
//      to a known bibkey.
//
// Documented in STYLE.md §5. Ported from ssm-foundations/scripts/check-bibkeys.mjs,
// retargeted to this repo's guides/web/ layout.
//
// Exit 0 = clean. Exit 1 = at least one violation; emits all offenders.

import { readFile, readdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');
const BIB_PATH = path.join(REPO_ROOT, 'guides/web/bibliography.bib');
const CHAPTERS_DIR = path.join(REPO_ROOT, 'guides/web/src/content/chapters');

// <firstauthor> = lowercase letters; <year> = 4 digits; <firstword> = letter
// followed by lowercase letters/digits (so `s4`, `mamba2` are accepted).
const BIBKEY_FORMAT = /^[a-z]+\d{4}[a-z][a-z0-9]*$/;

async function loadBibkeys() {
    if (!existsSync(BIB_PATH)) return new Set();
    const bib = await readFile(BIB_PATH, 'utf-8');
    const keys = new Set();
    for (const m of bib.matchAll(/^@\w+\{([^,\s]+)\s*,/gm)) keys.add(m[1]);
    return keys;
}

async function loadCitations() {
    if (!existsSync(CHAPTERS_DIR)) return [];
    const entries = await readdir(CHAPTERS_DIR);
    const cites = [];
    for (const entry of entries) {
        if (!entry.endsWith('.mdx')) continue;
        const mdx = await readFile(path.join(CHAPTERS_DIR, entry), 'utf-8');
        const lines = mdx.split('\n');
        for (let i = 0; i < lines.length; i++) {
            for (const m of lines[i].matchAll(/<Cite\s+key="([^"]+)"/g)) {
                cites.push({ file: entry, line: i + 1, key: m[1] });
            }
        }
    }
    return cites;
}

async function main() {
    const violations = [];

    const bibkeys = await loadBibkeys();
    for (const key of bibkeys) {
        if (key === 'placeholder') continue; // scaffold placeholder; removed once real entries land
        if (!BIBKEY_FORMAT.test(key)) {
            violations.push(
                `bibliography.bib: bibkey \`${key}\` does not match <firstauthor><year><firstword> (regex ${BIBKEY_FORMAT})`,
            );
        }
    }

    const cites = await loadCitations();
    const distinctCiteKeys = new Set(cites.map((c) => c.key));
    for (const cite of cites) {
        if (!bibkeys.has(cite.key)) {
            violations.push(
                `${cite.file}:${cite.line}: <Cite key="${cite.key}" /> not found in bibliography.bib`,
            );
        }
    }

    if (violations.length > 0) {
        console.error('check-bibkeys: violations found');
        for (const v of violations) console.error('  ' + v);
        console.error(`\nTotal: ${violations.length} violation(s).`);
        console.error('See STYLE.md §5 for the bibkey convention.');
        process.exit(1);
    }

    console.log(
        `check-bibkeys: ok (${bibkeys.size} bibkeys, ${cites.length} citations across ${distinctCiteKeys.size} distinct keys)`,
    );
}

main().catch((e) => {
    console.error(e);
    process.exit(1);
});
