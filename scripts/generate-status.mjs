#!/usr/bin/env node
// generate-status.mjs — auto-regenerate docs/STATUS.md from chapter state.
//
// Walks guides/web/src/content/chapters/ch##-*.mdx, parses frontmatter, counts
// content markers (exercises, citations, figures, theorems), and counts companion
// files under experiments/{python,jax,julia}/weekNN/. Emits a canonical per-chapter
// table to docs/STATUS.md with a `**Verified:** YYYY-MM-DD` header that
// `make status-check` staleness-gates at <=14 days.
//
// Ported from ssm-foundations/scripts/generate-status.mjs, retargeted to this
// repo's layout: chapters live under guides/web/, companions follow the
// three-language convention experiments/{python,jax,julia}/weekNN/.
//
// roadmap.md remains the canonical 28-week syllabus; this file reports only what
// is actually authored as chapter files (an empty table = no chapters authored yet).
//
// Usage:
//   node scripts/generate-status.mjs          # writes docs/STATUS.md
//   node scripts/generate-status.mjs --check  # exits 1 if STATUS.md is stale

import { readFile, readdir, writeFile, mkdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');
const CHAPTERS_DIR = path.join(REPO_ROOT, 'guides/web/src/content/chapters');
const EXPERIMENTS_DIR = path.join(REPO_ROOT, 'experiments');
const STATUS_PATH = path.join(REPO_ROOT, 'docs/STATUS.md');
const STALENESS_DAYS = 14;

const STATUS_ORDER = [
    'implemented',
    'chapter_only',
    'reading_only',
    'prose_only',
    'code_only',
    'scaffolded',
    'planned',
];

// Companion languages and the file extension that counts for each.
const COMPANION_LANGS = [
    ['python', '.py'],
    ['jax', '.py'],
    ['julia', '.jl'],
];

function parseFrontmatter(mdx) {
    const match = mdx.match(/^---\n([\s\S]*?)\n---/);
    if (!match) return {};
    const fm = {};
    for (const line of match[1].split('\n')) {
        const m = line.match(/^(\w+):\s*(.*)$/);
        if (m) {
            let v = m[2].trim();
            if (v.startsWith("'") && v.endsWith("'")) v = v.slice(1, -1);
            if (v.startsWith('"') && v.endsWith('"')) v = v.slice(1, -1);
            fm[m[1]] = v;
        }
    }
    return fm;
}

// Return the body of a `## <heading>` section (up to the next `## ` or EOF).
function extractSection(mdx, heading) {
    const re = new RegExp(`^##\\s+${heading}\\b.*$`, 'm');
    const start = mdx.search(re);
    if (start === -1) return '';
    const rest = mdx.slice(start);
    const bodyStart = rest.indexOf('\n');
    if (bodyStart === -1) return '';
    const body = rest.slice(bodyStart + 1);
    const nextH2 = body.search(/^##\s/m);
    return nextH2 === -1 ? body : body.slice(0, nextH2);
}

function countMarkers(mdx) {
    const lines = mdx.split('\n').length;
    // Exercises follow STYLE.md §7: a numbered list under "## Exercises" (each item
    // "N. **(Prove|Derive|…)**") with an inline <details><summary>Solution…</summary>.
    // The legacy "### Exercise N" / "### Solution to Exercise" heading forms are also
    // counted for portability.
    const exerciseSection = extractSection(mdx, 'Exercises');
    const exerciseHeadings =
        (mdx.match(/^### Exercise \d/gm) || []).length +
        (exerciseSection.match(/^\d+\.\s/gm) || []).length;
    const solutionHeadings =
        (mdx.match(/^### Solution to Exercise/gm) || []).length +
        (mdx.match(/<summary>\s*Solution/gi) || []).length;
    const figures = (mdx.match(/<Figure\s/g) || []).length;
    const theorems = (mdx.match(/<Theorem\s/g) || []).length;
    const marginNotes = (mdx.match(/<MarginNote[\s>]/g) || []).length;
    const citeKeys = new Set();
    for (const m of mdx.matchAll(/<Cite\s+key="([^"]+)"/g)) {
        citeKeys.add(m[1]);
    }
    return {
        lines,
        exerciseHeadings,
        solutionHeadings,
        figures,
        theorems,
        marginNotes,
        distinctCitations: citeKeys.size,
    };
}

async function countCompanionFiles(week) {
    // Companions live at experiments/<lang>/week<NN>/.
    const weekDir = `week${String(week).padStart(2, '0')}`;
    const result = { python: 0, jax: 0, julia: 0 };
    for (const [lang, ext] of COMPANION_LANGS) {
        const dir = path.join(EXPERIMENTS_DIR, lang, weekDir);
        if (!existsSync(dir)) continue;
        try {
            const entries = await readdir(dir);
            for (const e of entries) {
                if (e === '__pycache__' || e.startsWith('.')) continue;
                if (e.endsWith(ext)) result[lang]++;
            }
        } catch {
            // ignore unreadable dirs
        }
    }
    return result;
}

async function collectChapters() {
    if (!existsSync(CHAPTERS_DIR)) return [];
    const entries = await readdir(CHAPTERS_DIR);
    const chapters = [];
    for (const entry of entries) {
        if (!entry.endsWith('.mdx')) continue;
        const m = entry.match(/^(ch\d+)-(.+)\.mdx$/);
        if (!m) continue; // skip non-chapter files (e.g. the scaffold's week01-hello-world demo)
        const mdx = await readFile(path.join(CHAPTERS_DIR, entry), 'utf-8');
        const fm = parseFrontmatter(mdx);
        const markers = countMarkers(mdx);
        const week = parseInt(fm.week || '0', 10);
        const companions = await countCompanionFiles(week);
        chapters.push({
            slug: m[1],
            week,
            part: fm.part || '',
            title: fm.title || '',
            status: fm.status || 'unknown',
            ...markers,
            companions,
        });
    }
    chapters.sort((a, b) => a.week - b.week);
    return chapters;
}

function statusRollup(chapters) {
    const counts = {};
    for (const s of STATUS_ORDER) counts[s] = 0;
    for (const c of chapters) counts[c.status] = (counts[c.status] || 0) + 1;
    return counts;
}

function renderStatusMd(chapters, verifiedDate) {
    const rollup = statusRollup(chapters);
    const totalImplemented = rollup.implemented || 0;
    const totalChapters = chapters.length;
    const sumExercises = chapters.reduce((s, c) => s + c.exerciseHeadings, 0);
    const sumSolutions = chapters.reduce((s, c) => s + c.solutionHeadings, 0);
    const sumCitations = chapters.reduce((s, c) => s + c.distinctCitations, 0);
    const sumFigures = chapters.reduce((s, c) => s + c.figures, 0);
    const sumTheorems = chapters.reduce((s, c) => s + c.theorems, 0);
    const sumCompanions = chapters.reduce(
        (s, c) => s + c.companions.python + c.companions.jax + c.companions.julia,
        0,
    );

    let md = '# Status snapshot — rl_and_control\n\n';
    md += `**Verified:** ${verifiedDate}\n\n`;
    md += 'Auto-generated by `scripts/generate-status.mjs`. Do not edit by hand; ';
    md += 're-run via `make status-snapshot`. `make status-check` fails if this ';
    md += `file's verified date is more than ${STALENESS_DAYS} days stale.\n\n`;
    md += 'The canonical 28-week syllabus is `roadmap.md`; this snapshot reports only ';
    md += 'what is authored as chapter files under `guides/web/src/content/chapters/`. ';
    md += 'An empty table means no curriculum chapters are authored yet.\n\n';

    md += '## Per-chapter\n\n';
    md += '| Ch | Wk | Part | Status | Lines | Theorems | Exercises | Solutions | Figures | Cites | Python | JAX | Julia |\n';
    md += '|----|----|------|--------|-------|----------|-----------|-----------|---------|-------|--------|-----|-------|\n';
    if (chapters.length === 0) {
        md += '| _(none authored yet)_ | | | | | | | | | | | | |\n';
    }
    for (const c of chapters) {
        md += `| ${c.slug} | ${c.week} | ${c.part} | \`${c.status}\` | ${c.lines} | ${c.theorems} | ${c.exerciseHeadings} | ${c.solutionHeadings} | ${c.figures} | ${c.distinctCitations} | ${c.companions.python} | ${c.companions.jax} | ${c.companions.julia} |\n`;
    }

    md += '\n## Rollup\n\n';
    md += `- **Chapters authored:** ${totalChapters} (of 28 planned in roadmap.md); ${totalImplemented} \`implemented\`.\n`;
    md += '- **Status breakdown:**';
    let first = true;
    for (const s of STATUS_ORDER) {
        if (rollup[s] > 0) {
            md += first ? ' ' : ', ';
            md += `\`${s}\`: ${rollup[s]}`;
            first = false;
        }
    }
    md += first ? ' _(no chapters)_.\n' : '.\n';
    md += `- **Content totals (sum across chapters):** ${sumTheorems} theorems, ${sumExercises} exercises (${sumSolutions} full solutions), ${sumFigures} figures, ${sumCitations} citation slots (per-chapter distinct; overall distinct may be smaller).\n`;
    md += `- **Companion files (.py + .jl, excluding __pycache__):** ${sumCompanions} across experiments/{python,jax,julia}/weekNN/.\n\n`;

    md += '## Notes\n\n';
    md += '- `Cites` is the count of *distinct* `<Cite key="...">` keys per chapter; the canonical bibliography is `guides/web/bibliography.bib`.\n';
    md += '- Companion counts ignore `__pycache__/` and dotfiles; companions follow the three-language convention `experiments/{python,jax,julia}/weekNN/`.\n';
    md += '- Status taxonomy is the 7-state set from `CLAUDE.md` §"Status taxonomy (7-state)".\n';

    return md;
}

async function check() {
    if (!existsSync(STATUS_PATH)) {
        console.error('docs/STATUS.md does not exist; run `node scripts/generate-status.mjs` to create it.');
        process.exit(1);
    }
    const content = await readFile(STATUS_PATH, 'utf-8');
    const m = content.match(/\*\*Verified:\*\*\s+(\d{4}-\d{2}-\d{2})/);
    if (!m) {
        console.error('docs/STATUS.md missing a `**Verified:** YYYY-MM-DD` line.');
        process.exit(1);
    }
    const verified = new Date(m[1] + 'T00:00:00Z');
    const ageDays = (Date.now() - verified.getTime()) / (1000 * 60 * 60 * 24);
    if (ageDays > STALENESS_DAYS) {
        console.error(
            `docs/STATUS.md is ${ageDays.toFixed(1)} days stale (verified ${m[1]}, limit ${STALENESS_DAYS}).`,
        );
        console.error('Re-run `make status-snapshot` to refresh.');
        process.exit(1);
    }
    console.log(`status-check: ok (verified ${m[1]}, age ${ageDays.toFixed(1)}d <= ${STALENESS_DAYS}d)`);
}

async function main() {
    const args = process.argv.slice(2);
    if (args.includes('--check')) {
        await check();
        return;
    }
    const chapters = await collectChapters();
    const today = new Date().toISOString().slice(0, 10);
    const md = renderStatusMd(chapters, today);
    await mkdir(path.dirname(STATUS_PATH), { recursive: true });
    await writeFile(STATUS_PATH, md);
    console.log(`generate-status: wrote docs/STATUS.md (${chapters.length} chapters, verified ${today})`);
}

main().catch((e) => {
    console.error(e);
    process.exit(1);
});
