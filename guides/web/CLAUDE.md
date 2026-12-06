# rl-and-control guide — AI authoring guide

This book is built with `@brandon_m_behring/book-scaffold-astro` (academic profile; the version is
pinned in `package.json`).

**Where things live:**

- Chapters: `src/content/chapters/ch##-<slug>.mdx`. The schema in `src/content.config.ts` is the
  package's exported `academicChapterSchema` (7-state status, provenance) extended with the
  `control`/`convergence` parts; the preset is passed explicitly (`{ preset: 'academic' }`).
- Theorem numbers: an `id`'d `<Theorem>` is numbered from `labels.json` with per-kind counters
  (`numberStyle: 'per-kind'` in `astro.config.mjs`); a literal `n=` must agree or `validate` fails.
- `<CodeRef>` links resolve against `githubRepo` in `astro.config.mjs`.
- Components, layouts and default routes, including the `/` landing page (fed by `title` and
  `description` in `astro.config.mjs`): `@brandon_m_behring/book-scaffold-astro/...`. There is no
  `src/pages/`; do not add a local `index.astro`, which would override that landing page.
- KaTeX macros: `astro.config.mjs` (`katexMacros`).
- Bibliography: `bibliography.bib` → `src/data/references.json` via `npm run build:bib`.
- Cross-references: ids on `<Theorem>` / `<Figure>` → `src/data/labels.json` via `npm run build:labels`.
- Figures: `public/figures/ch##/<slug>.png`, each produced by a companion script under `experiments/`.

**Toolkit reference:** [PACKAGE_DESIGN.md](https://github.com/brandon-behring/book-scaffold-astro/blob/main/PACKAGE_DESIGN.md) — single source of truth for the API. File issues at https://github.com/brandon-behring/book-scaffold-astro/issues with label `consumer:rl-and-control`.

This is the broader RL+control+convergence curriculum; the sibling formal RL-math reference lives separately at `mathematical.brandon-behring.dev/reinforcement-learning/`. Repo-level authoring conventions are in the top-level `STYLE.md`; the per-week workflow is `docs/AUTHORING_PLAYBOOK.md`.
