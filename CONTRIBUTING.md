# Contributing

This is a personal research and authoring repository for a 28-week
curriculum bridging reinforcement learning and control theory from
fundamentals to convergence. Issues and pull requests are welcome but
expectations should be calibrated.

- **Typos, broken links, factual errors, magnitude-checking fact-checks
  on empirical claims**: please open an issue or send a small PR. These
  are the easiest contributions to accept. The guide's authoring
  conventions (see [`STYLE.md`](STYLE.md)) cover the expected format.
- **Larger structural suggestions** (new week ordering, alternative
  derivations, missing references, additional exercises): an issue first
  to discuss scope. The 28-week design is load-bearing; structural changes
  need alignment with the curriculum plan in [`roadmap.md`](roadmap.md) and
  [`notes/curriculum_design.md`](notes/curriculum_design.md).
- **New chapters or substantial prose**: probably best as a fork. The
  voice and pedagogy are deliberate (and personal); building on top of the
  source is usually a cleaner path than folding contributions back.

## License

This repository uses a code/content license split — see
[`LICENSE`](LICENSE) and [`LICENSE-CONTENT`](LICENSE-CONTENT).

- **Code** ([`experiments/`](experiments/), [`scripts/`](scripts/), the
  Astro/TypeScript site under [`guides/web/`](guides/web/), build configs):
  MIT — see [`LICENSE`](LICENSE).
- **Prose** (chapter MDX, [`audits/`](audits/), [`notes/`](notes/),
  [`STYLE.md`](STYLE.md), README, roadmap): CC BY 4.0 — see
  [`LICENSE-CONTENT`](LICENSE-CONTENT).

Submitting a PR means you agree to license your contribution under those
terms (MIT for code changes, CC BY 4.0 for prose changes).

## Local development

```bash
# Web guide (guides/web/)
cd guides/web && npm install && npm run dev   # localhost:4321, hot reload
npm run build                                 # production build

# Repo-wide gate (from the repo root)
make check                                    # guide: lint + status-check + build
```

Companion code (from the repo root):

```bash
make test-unit            # tier1, ~seconds (pre-commit gate)
make test-integration     # tier1+2 (pre-push / CI gate)
make test-julia           # Julia companion suites
.venv/bin/python -m pytest experiments/python/week02 -q
```

The repo's pre-commit hooks run a global gitleaks wrapper plus the tier1
companion gate; pre-push runs tier1+tier2. See the [`Makefile`](Makefile)
for the full target list.

## Authoring a new chapter

See [`STYLE.md`](STYLE.md) for the canonical conventions (frontmatter
schema, KaTeX macros, component vocabulary, theorem cross-ref IDs, bibkey
format, figure paths, exercise structure, companion references, margin
notes, voice). New chapters advance through the 7-state status taxonomy
documented in [`CLAUDE.md`](CLAUDE.md); the live per-chapter snapshot is
[`docs/STATUS.md`](docs/STATUS.md) (auto-generated — never hand-edited).

## What's in the repo

- [`roadmap.md`](roadmap.md) — the canonical 28-week syllabus (the plan)
- [`guides/web/src/content/chapters/`](guides/web/src/content/chapters/) —
  chapter MDX files (14 of 28 authored as of the latest
  [STATUS.md](docs/STATUS.md))
- [`experiments/`](experiments/) — Python / JAX / Julia companion code
- [`audits/`](audits/) — dated claim-vs-artifact audits
- [`guides/web/bibliography.bib`](guides/web/bibliography.bib) — single
  source of truth for citations
- [`STYLE.md`](STYLE.md) — authoring conventions
- [`CLAUDE.md`](CLAUDE.md) — project guide

## Filing issues

- **Guide content issues** (prose, exercises, audits): use the templates
  under [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/).
- **Companion code issues** (Python / JAX / Julia): use the companion-code
  template.
- **Toolkit (book-scaffold-astro) issues**: file at
  [book-scaffold-astro](https://github.com/brandon-behring/book-scaffold-astro/issues)
  with label `consumer:rl-and-control`.

## Companion repo

The SSM/Mamba companion curriculum is published as
[`ssm-foundations`](https://github.com/brandon-behring/ssm-foundations); the
Week 24 bridge (SSM world models for control) connects the two.
