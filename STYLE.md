# STYLE.md — authoring conventions for the rl_and_control guide

This file codifies the **stable, mechanically-enforced** authoring conventions
for the Astro/MDX academic book under `guides/web/`. It is intentionally a
**lean starter**: the cross-repo-stable rules (frontmatter, citations,
cross-references, components, macros, the validate gate) are fixed here now;
the *lived-practice* conventions (exercise counts, section structure, voice)
are deferred and will be codified from Week 1 as real chapters establish them.

**Drift rule (§12).** When a chapter introduces a convention this document
doesn't cover, update STYLE.md in the same commit. If this document and the most
recently authored chapter disagree, **lived practice in that chapter wins** and
this document is updated to match. Grow this file from real chapters — do not
pre-write speculative conventions.

Sibling references: `ssm-foundations/STYLE.md` (the academic-preset original this
ports from) and `post_transformers/guides/STANDARDS.md` (the LaTeX-side
equivalent). Scope here is chapter MDX prose + Astro components consumed from
`@brandon_m_behring/book-scaffold-astro` (academic profile). Companion code
follows its own language conventions (`experiments/` + `pyproject.toml`).

---

## 1. Chapter skeleton

**File layout.** Each chapter lives at
`guides/web/src/content/chapters/ch##-<slug>.mdx`. The schema is enforced by
`guides/web/src/content.config.ts` via `defineBookSchemas()`.

**Frontmatter — five required fields:**

```yaml
---
week: <integer>          # ordering (1..28); matches roadmap.md week number
part: foundations | control | convergence   # the three curriculum parts
title: '<Title Case>'
status: implemented | chapter_only | reading_only | prose_only | code_only | scaffolded | planned
description: '<one-sentence description, shown in TOC + meta tags>'
---
```

The 7-state `status` taxonomy is documented in `CLAUDE.md` §"Status taxonomy
(7-state)"; `docs/STATUS.md` is generated from it (do not hand-edit).

**Opening NoteBox.** Every chapter opens with a single `<NoteBox>` titled
"Chapter X — at a glance" containing **Goal** (1–2 sentences), **Reading time**,
and a **Key insight / DP-bridge hook** (one paragraph naming what the chapter
contributes to the dynamic-programming spine — e.g. the LQR/Bellman/Riccati
identity, MPC as online approximate DP).

**Section structure.** Positional, not numeric: content sections → "What's
next" → Exercises → Solutions → Companion code, in that order. *Exact exercise
counts and section depth are deferred to Week 1 (§7).*

---

## 2. Math notation (KaTeX macros)

The academic preset ships a base macro library — **reuse it, do not redefine.**
Already available (verified in the installed package):

| Available macro | Meaning |
|---|---|
| `\statevec` `\statemat` `\inputmat` `\outputmat` `\feedmat` | state x; system matrices A, B, C, D |
| `\statedim` `\inputdim` `\seqlen` `\stepsize` `\discA` `\discB` | dims; step Δ; discrete-time A_d, B_d |
| `\jacobian` `\spectralradius` `\spec` `\lyapexp` `\floquet` `\monodromy` | J; ρ; spectrum; Lyapunov/Floquet |
| `\E` `\Prob` `\Var` `\Cov` | expectation, probability, variance, covariance |
| `\argmax` `\argmin` `\norm` `\abs` `\ip` `\tr` `\rank` `\diag` `\ddt` `\pderiv` `\bigO` | operators |
| `\R` `\C` `\N` `\Z` | number sets |

**RL/control macros to add** (NOT in the preset; declare in `katexMacros` in
`guides/web/astro.config.mjs` **as a chapter first needs one** — upstream-first /
lean):

| Macro (proposed) | Meaning |
|---|---|
| `\policy` | policy π |
| `\valuefn` `\qfn` | value V, action-value Q |
| `\optvaluefn` `\optqfn` | optimal V\*, Q\* |
| `\bellman` `\bellmanopt` | Bellman operator 𝒯, optimality operator 𝒯\* |
| `\discount` | discount γ |
| `\statespace` `\actionspace` | 𝒮, 𝒜 |
| `\reward` `\transition` | reward r, transition kernel P |
| `\advantage` `\return` | advantage Aᵖ, return G |
| `\lqrgain` `\riccati` `\costtogo` `\hamiltonian` `\horizon` | control: K, P, J, H, N |

When adding macros, verify the preset's base library still loads after the edit
(see book-scaffold recipe `15-defining-styles.md`). Declare the macros a chapter
uses in a frontmatter `{/* ... */}` comment for reader orientation.

---

## 3. Components vocabulary

Five canonical components from the academic preset:

```mdx
import NoteBox from '@brandon_m_behring/book-scaffold-astro/components/NoteBox.astro';
import Theorem from '@brandon_m_behring/book-scaffold-astro/components/Theorem.astro';
import Cite from '@brandon_m_behring/book-scaffold-astro/components/Cite.astro';
import MarginNote from '@brandon_m_behring/book-scaffold-astro/components/MarginNote.astro';
import Figure from '@brandon_m_behring/book-scaffold-astro/components/Figure.astro';
```

| Component | Use |
|---|---|
| `NoteBox` | Chapter-opening "at a glance" box. |
| `Theorem` | Definitions, theorems, propositions, lemmas, examples, remarks. `type=` ∈ {definition, theorem, proposition, lemma, example, remark}. |
| `Cite` | Inline citations to `bibliography.bib`. |
| `MarginNote` | Side commentary, asides, DP-bridge connections. |
| `Figure` | Images produced by companion code. |

---

## 4. Theorem / Figure cross-references

**ID format:** `id="ch##:<type>:<slug>"` on every `<Theorem>` and `<Figure>`
(slug short-kebab-case; `<type>` abbreviated: definition→`def`, theorem→`thm`,
proposition→`prop`). When the slug self-disambiguates the type prefix may be
elided. Enforced by `scripts/check-xref-labels.mjs`; collected via
`npm run build:labels` → `src/data/labels.json`.

```mdx
<Theorem id="ch01:def:mdp" type="definition">...</Theorem>
<Theorem id="ch13:thm:lqr-riccati" type="theorem">...</Theorem>
```

---

## 5. Citations

**Bibkey format:** `<firstauthor><year><firstword>` — lowercase, no separators;
first author surname + first significant title word (skip "A", "The", "On").
Byte-identical with the convention in `ssm-foundations` and `post_transformers`,
so cross-repo references stay consistent. Examples:

- `sutton2018reinforcement` — Sutton & Barto 2018, "Reinforcement Learning…"
- `bellman1957dynamic` — Bellman 1957, "Dynamic Programming"
- `watkins1992qlearning` — Watkins & Dayan 1992, "Q-learning"

**Workflow:** add to `bibliography.bib` → `npm run build:bib` → cite with
`<Cite key="<bibkey>" />`. Enforced by `scripts/check-bibkeys.mjs` (format regex
+ `<Cite>` resolution).

---

## 6. Figures

**Path:** `src="/figures/ch##/<slug>.png"`; file at
`guides/web/public/figures/ch##/<slug>.png`, produced by a companion script.
**Caption** describes the *actual* figure content (parameters, system, observed
magnitudes) and credits the producer: "Produced by
`experiments/<lang>/weekNN/<script>`." **Alt text** required, descriptive,
succinct. Caption-vs-actual mismatch is a truthfulness debt.

---

## 7. Exercises  *(deferred — established from Week 1)*

Convention TBD. Week 1 sets the default count and short/long split; codify here
once it exists. Until then: include exercises that reinforce the chapter's
load-bearing ideas, short (computational) solutions inline via `<details>`, long
(theory) solutions in a dedicated late section.

## 8. Companion code

**Location:** `experiments/{python,jax,julia}/weekNN/` (the repo's three-language
convention — see `CLAUDE.md`). NOT a top-level `companions/` dir.

**Reference style:** narrative (no `<Companion>` component). The last section
lists the chapter's companions in prose with run commands, e.g.:

```bash
PYTHONPATH=. python experiments/python/week01/value_iteration.py
```

**Port-credit convention:** any companion file derived from `post_transformers`
or `ssm-foundations` cites its source in the first docstring/comment block with
an absolute GitHub URL pinned to `main`.

**Tests** validate mathematical correctness (convergence to known optima, not
just "runs") — see `CLAUDE.md` testing standards.

## 9. Margin notes

~3 per chapter, topically tied, additive (never load-bearing). Length not capped
(MDX/web flow). Good topics: technical asides, DP-bridge connections,
forward/backward chapter references.

## 10. Voice and pedagogy  *(deferred — established from Week 1)*

Audience: applied-math reader (dynamical systems, optimization, probability) —
no primers; assume the reader knows the prerequisites. Rigor-first ordering and
the DP-bridge lens are the through-lines. Detailed voice conventions are codified
from Week 1's lived practice per §12.

---

## 11. Authoring checklist (mechanical minimum)

Before advancing a chapter's `status:`, verify:

- [ ] Frontmatter has the 5 required fields (week, part, title, status, description).
- [ ] Opening `<NoteBox>` "Chapter X — at a glance" with Goal + Reading time + Key insight / DP-bridge hook.
- [ ] KaTeX macros used are either preset built-ins (§2) or declared in `katexMacros`; new ones documented in §2.
- [ ] All `<Theorem>` / `<Figure>` carry `id="ch##:<type>:<slug>"`.
- [ ] All `<Cite key="...">` resolve in `bibliography.bib`; new bibkeys match `<firstauthor><year><firstword>`.
- [ ] Figures: `src` under `/figures/ch##/`, caption credits the producer, alt + caption describe actual content.
- [ ] Companion references are narrative with run commands; port-credit headers where derived.
- [ ] No emojis in chapter prose, frontmatter, or commit messages.
- [ ] `make check` (or `cd guides/web && npm run validate`) passes.

---

## 12. Drift and updates

See the drift rule at the top. Deferred sections (§7, §10) are filled from Week 1
onward. New deliberate deviations get an entry in §13.

## 13. Known exceptions

*(none yet — Week 1 establishes the baselines)*
