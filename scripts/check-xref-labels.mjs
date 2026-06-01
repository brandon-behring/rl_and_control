#!/usr/bin/env node
// check-xref-labels.mjs — validate <Theorem id="..."> and <Figure id="..."> format.
//
// Per STYLE.md §4, IDs follow either:
//   - ch##:<type>:<slug>  (<type> ∈ def|thm|prop|lemma|ex|rem|fig; <slug> kebab)
//   - ch##:<slug>         (when the slug self-disambiguates)
// <Figure> IDs are required; <Theorem> IDs are optional but validated when present.
// Duplicate IDs across chapters are an error.
//
// Ported from ssm-foundations/scripts/check-xref-labels.mjs, retargeted to
// this repo's guides/web/ layout. Exit 0 = clean; exit 1 = at least one violation.

import { readFile, readdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');
const CHAPTERS_DIR = path.join(REPO_ROOT, 'guides/web/src/content/chapters');

const ID_FORMAT = /^ch\d{2}:([a-z]+:)?[a-z0-9][a-z0-9-]*$/;
const ALLOWED_TYPE_PREFIXES = new Set(['def', 'thm', 'prop', 'lemma', 'ex', 'rem', 'fig']);

async function main() {
    const violations = [];
    const seenIds = new Map(); // id -> [{file, line}]

    if (!existsSync(CHAPTERS_DIR)) {
        console.log('check-xref-labels: ok (no chapters dir yet)');
        return;
    }

    const entries = await readdir(CHAPTERS_DIR);
    for (const entry of entries) {
        if (!entry.endsWith('.mdx')) continue;
        const mdx = await readFile(path.join(CHAPTERS_DIR, entry), 'utf-8');
        const lines = mdx.split('\n');

        for (let i = 0; i < lines.length; i++) {
            const line = lines[i];
            const isTheorem = line.includes('<Theorem');
            const isRealFigure = line.includes('<Figure ');
            if (!isTheorem && !isRealFigure) continue;

            const idMatch = line.match(/\bid="([^"]+)"/);
            if (!idMatch) {
                if (isRealFigure) {
                    violations.push(
                        `${entry}:${i + 1}: <Figure> is missing a required id="ch##:fig:<slug>"`,
                    );
                }
                continue;
            }
            const id = idMatch[1];

            if (!ID_FORMAT.test(id)) {
                violations.push(
                    `${entry}:${i + 1}: id="${id}" does not match ch##:[<type>:]<slug> (regex ${ID_FORMAT})`,
                );
                continue;
            }

            const parts = id.split(':');
            if (parts.length === 3 && !ALLOWED_TYPE_PREFIXES.has(parts[1])) {
                violations.push(
                    `${entry}:${i + 1}: id="${id}" uses unknown type prefix "${parts[1]}"; allowed: ${[...ALLOWED_TYPE_PREFIXES].sort().join(', ')}`,
                );
            }

            if (!seenIds.has(id)) seenIds.set(id, []);
            seenIds.get(id).push({ file: entry, line: i + 1 });
        }
    }

    for (const [id, occ] of seenIds) {
        if (occ.length > 1) {
            const locs = occ.map((o) => `${o.file}:${o.line}`).join(', ');
            violations.push(`duplicate id="${id}" at ${locs}`);
        }
    }

    if (violations.length > 0) {
        console.error('check-xref-labels: violations found');
        for (const v of violations) console.error('  ' + v);
        console.error(`\nTotal: ${violations.length} violation(s).`);
        console.error('See STYLE.md §4 for the cross-reference ID convention.');
        process.exit(1);
    }

    const total = [...seenIds.values()].reduce((s, occ) => s + occ.length, 0);
    console.log(`check-xref-labels: ok (${seenIds.size} distinct IDs across ${total} occurrences)`);
}

main().catch((e) => {
    console.error(e);
    process.exit(1);
});
