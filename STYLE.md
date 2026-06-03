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

**Caveat (part enum).** The academic schema's `part` enum currently differs from
the curriculum's three parts; only `foundations` validates today — see §13 for the
constraint and the pre-Week-11 fix.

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
| `\E` `\Prob` | expectation $\mathbb{E}$, probability $\mathbb{P}$ |
| `\argmax` `\argmin` `\norm` `\abs` `\ip` `\tr` `\spec` `\rank` `\diag` `\ddt` `\pderiv` `\bigO` | operators |
| `\R` `\C` `\N` `\Z` | number sets |

**RL macros — wired now (Week 1).** Declared in `guides/web/astro.config.mjs`
`katexMacros`, shallow-merged over the base set. Note the case convention:
`\valuefn` is lowercase $v$ (a *true* value) and `\transition` is lowercase $p$
(the dynamics) — uppercase $V$/$P$ are written literally for iterates/matrices.

| Macro | Expands to | Meaning |
|---|---|---|
| `\policy` | `\pi` | policy |
| `\valuefn` `\qfn` | `v` `q` | state-/action-value (true) |
| `\optvaluefn` `\optqfn` | `v_{*}` `q_{*}` | optimal values |
| `\bellman` `\bellmanopt` | `\mathcal{T}` `\mathcal{T}^{*}` | Bellman expectation / optimality operators |
| `\discount` | `\gamma` | discount |
| `\statespace` `\actionspace` | `\mathcal{S}` `\mathcal{A}` | state / action sets |
| `\reward` `\transition` | `r` `p` | reward / dynamics |
| `\defeq` | `\doteq` | "is defined as" |
| `\advantage` `\return` | `A` `G` | advantage / return (wired Week 7) |
| `\ctrbmat` `\obsvmat` | `\mathcal{C}` `\mathcal{O}` | controllability / observability matrices (wired Week 12) |
| `\lqrgain` `\riccati` `\costtogo` `\hamiltonian` `\horizon` | `K` `P` `J` `\mathcal{H}` `N` | LQR gain / Riccati matrix / cost-to-go / Hamiltonian / horizon (wired Week 13) |
| `\lyap` `\liederiv` `\classK` | `V` `\mathcal{L}` `\mathcal{K}` | Lyapunov function / Lie derivative / class-𝒦 functions (wired Week 14) |

**Deferred macros:** none — the Part II control set is fully wired. Declare any further
macro when a chapter first needs it (the lean rule, §12).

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
| `Theorem` | Definitions, theorems, propositions, lemmas, corollaries, examples, remarks, proofs. The prop is **`kind=`** (not `type=`) ∈ {theorem, proposition, lemma, corollary, definition, example, exercise, remark, proof}. Auto-numbering is deferred upstream — pass `n="<week>.<k>"` (e.g. `1.1`) manually. |
| `Cite` | Inline citations to `bibliography.bib`. |
| `MarginNote` | Side commentary, asides, DP-bridge connections. |
| `Figure` | Images produced by companion code. |

---

## 4. Theorem / Figure cross-references

**ID format:** `id="ch##:<type>:<slug>"` on every `<Theorem>` and `<Figure>`
(slug short-kebab-case). Allowed `<type>` prefixes (enforced by
`scripts/check-xref-labels.mjs`): `def`, `thm`, `prop`, `lemma`, `ex`, `rem`,
`fig`. A **corollary** or **proof** has no prefix in that set — use the slug-only
form `id="ch##:<slug>"` (the linter permits it). Collected via
`npm run build:labels` → `src/data/labels.json`. Note `kind=` (the component prop)
and the id `<type>` prefix are independent — e.g. a corollary is
`kind="corollary"` with id `ch01:fixed-point`.

```mdx
<Theorem id="ch01:def:mdp" kind="definition">...</Theorem>
<Theorem id="ch13:thm:lqr-riccati" kind="theorem">...</Theorem>
<Theorem id="ch01:fixed-point" kind="corollary">...</Theorem>
```

---

## 5. Citations

**Bibkey format:** `<firstauthor><year><token>` — lowercase, no separators: first
author surname + year + a short distinguishing token (the first significant title
word, *or* a conventional topic abbreviation). Enforced by the regex
`^[a-z]+\d{4}[a-z][a-z0-9]*$` (`scripts/check-bibkeys.mjs`). Keys must be
byte-identical with the dossier `bib_ledger.yml` entry they trace to (see
`references/SOURCE_HIERARCHY.md`). Examples — the keys actually seeded in
`bibliography.bib`:

- `sutton2018rl` — Sutton & Barto 2018, *Reinforcement Learning: An Introduction*
- `bellman1957dp` — Bellman 1957, *Dynamic Programming*
- `howard1960dp` — Howard 1960, *Dynamic Programming and Markov Processes*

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

## 7. Exercises  *(codified from Ch. 1)*

**Count & mix.** 4–6 exercises per chapter, each tagged by mode: **(Prove)**,
**(Derive)**, **(Compute)**, **(Implement)**, **(Extend)**. Aim for a spread —
at least one Prove, and one Implement that points at the companion.

**Solutions inline.** Each exercise carries its own solution immediately below it
in a collapsed `<details><summary>Solution</summary> … </details>` block (no
separate solutions section). Keep solutions terse — the key step or closed form,
not a full re-derivation.

**Reinforce the chapter.** Reuse the chapter's running objects so exercises and
code corroborate each other (Ch. 1's two-state MDP appears in both Exercise 3 and
the companion's correctness test).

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

**Dependencies & running.** Companions use the **repo-root `pyproject.toml`**
(numpy/scipy/matplotlib/gymnasium core; `[dev]` = pytest/black/ruff) — not per-week
configs. Keep the *core* module and its correctness test dependency-light (NumPy
only); isolate environment dependencies (Gymnasium, …) in a separate showcase file
with a guarded import, and skip env-dependent tests via `pytest.importorskip`. Run
from the repo root: `PYTHONPATH=. pytest experiments/python/weekNN/ -q`.

## 9. Margin notes

~3–4 per chapter, topically tied, additive (never load-bearing). Keep each to
~25 words (the upstream convention; not yet runtime-enforced). `variant=` ∈
{note, warning, tip}; `label=` sets the bracketed tag. Good topics: known-math
anchors, self-explanation prompts, DP-bridge connections, forward/backward
references.

## 10. Voice and pedagogy  *(codified from Ch. 1)*

Audience: applied-math reader (dynamical systems, optimization, probability) —
no primers; assume the prerequisites. Rigor-first, with the DP-bridge lens as the
through-line. The Ch. 1 rhythm, to be matched:

- **"Where we are" lead.** Open with a bold one-paragraph statement of the
  chapter's single load-bearing claim and how it serves the DP spine.
- **Gloss before formalism.** Precede every `<Theorem>` with one plain-language
  sentence saying what it will assert and why it matters.
- **Annotated proofs.** Lay proofs out as aligned equations with a
  `&& \text{(rule)}` justification per line; name the load-bearing step in prose.
- **Case convention.** Lowercase = true object ($\valuefn_\policy$), uppercase =
  estimate/iterate ($V_k$), per Sutton & Barto; state it in the notation table.
- **Margin notes carry asides, never the argument.**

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

- **`part` enum divergence (resolve before Week 11).** The academic schema in
  `book-scaffold-astro` enforces `part ∈ {foundations, ssm-core, beyond-ssm,
  integration, synthesis}` — SSM-flavoured. Only `foundations` overlaps this
  repo's curriculum parts (`foundations | control | convergence`). Ch. 1 uses
  `foundations` and validates; **Weeks 11+ (control) and 19+ (convergence) require
  the schema's `part` field overridden** in `guides/web/src/content.config.ts`
  (Zod `.extend()`) to accept the three curriculum parts. Pre-Week-11 task.
- **Theorem numbering.** Auto-numbering is deferred upstream, so `n=` is passed
  manually as `"<week>.<k>"` (e.g. `1.1`, `1.2`) — a per-kind counter within the
  chapter. Corollaries and proofs take the slug-only id form (no prefix in the
  linter's allowed set).
- **Survey / `chapter_only` exercises.** §7's "at least one (Prove) and one
  (Implement)" presupposes a companion. A reading-and-synthesis chapter with no
  companion (e.g. Week 10's robotics survey, `ch10`) may use analysis/extension tags
  — (Compute) / (Derive) / (Extend) — instead; the absence of (Prove)/(Implement)
  there is intentional, not a defect.
- **Inline math on one source line.** Every inline `$…$` must open and close on the
  same source line (display `$$…$$` blocks may span lines). A wrapped inline span whose
  continuation line carries `{…}` is parsed as a JSX expression by MDX/acorn and fails
  the build (`ReferenceError: <var> is not defined`); bit ch01 (list-marker variant)
  and ch08 (prose + proof).
