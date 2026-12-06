# rl-and-control guide (Astro/MDX)

The public book for this repo, built on
[`@brandon_m_behring/book-scaffold-astro`](https://github.com/brandon-behring/book-scaffold-astro)
(academic profile; the version is pinned in `package.json`). Live, pre-release, at
<https://rl-and-control-guide.brandon-behring.dev>.

## Getting started

```bash
npm ci
npm run dev    # http://localhost:4321
```

## Authoring

Chapters live in `src/content/chapters/ch##-<slug>.mdx`; `ch01-mdp-dp.mdx` is the template.
The authoring contract is the top-level [`STYLE.md`](../../STYLE.md); the per-week workflow is
[`docs/AUTHORING_PLAYBOOK.md`](../../docs/AUTHORING_PLAYBOOK.md).

## Gates and deploy

Run the gates from the repo root: `make check` (lint, status freshness, full build) is what CI's
Validate workflow runs. Deploys are automatic: a push to `main` that touches the guide runs
`.github/workflows/deploy.yml` (Cloudflare Workers + Static Assets; config in `wrangler.toml`).
Do not deploy by hand.
