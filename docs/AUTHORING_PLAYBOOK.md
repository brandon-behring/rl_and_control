# Per-week authoring playbook

How one curriculum week becomes a chapter, a companion, and a commit. The rules themselves live in
`STYLE.md` (chapter contract) and `CLAUDE.md` (tiers, gates, status taxonomy); this file is the order
of work and the traps that cost time before.

**Provenance.** The original playbook lived in a session plan file outside the repo
(`~/.claude/plans/what-is-the-full-jolly-rabbit.md`) and was lost (audit 2026-12-05, F22). This
rebuild draws on the archived W15 plan (`docs/plans/archive/2026-06-11_w15_mpc_fundamentals.md`,
the last week run end to end), the authoring memory, and `STYLE.md`. Keep it in the repo.

---

## 1. Pick the week and fix its scope

1. The next week is the lowest spine week that is `planned` in `docs/STATUS.md`; the narrative and
   any re-scope decision are in `docs/CURRENT_STATUS.md` and `notes/curriculum_design.md` §6.
2. Read `roadmap.md` §Week N in full: readings, Implement, Extend, Write. That section is the
   contract; the chapter's `roadmap_lines` will point at it.
3. Check `docs/plans/active/DEFERRED_IDEAS.md` before adding anything the roadmap does not ask for,
   and record there anything the week drops (a missed Implement item is a recorded deferral, never
   a silent one — audit F7).
4. For Weeks 16 to 28 open the week's brief first (`references/briefs/README.md`): the claim, the
   core that fits the slot, the numbers the companion must reproduce, and the statements to avoid.
   Then find the week's dossier in `references/dossiers/mapping.md` (bib ledger, dataset ledger,
   evidence-matrix family). Some weeks have none (W14 is "adjacent"); their citations are direct
   adds.
5. Check readings against `references/reading_inventory.md` and research-kb
   (no domain filter: most of the arXiv papers are filed under another domain; judge hits by
   title or arXiv id, and check that the source has text).
6. A week that spans sessions or needs owner choices gets a plan file:
   `docs/plans/active/YYYY-MM-DD_wNN_<slug>.md`, committed as `plan:`. Architectural choices
   (language, theorem depth, companion system) go to the owner option by option before work starts.

## 2. Companion first

The companion pins every number the chapter states, so it is written and green before the prose
that quotes it.

0. For Weeks 16 to 28 the numbers to reproduce are in the brief, and the script beside it
   (`references/briefs/oracles/`) computes them. It is an independent check, not the companion:
   write the companion without copying it.
1. Location: `experiments/<python|jax|julia>/weekNN/`. The language follows CLAUDE.md's
   three-language convention and the week's plan (W15 is Julia-first; Python only draws its figure).
2. Reuse tested code from earlier weeks by import, not by copy (W15 imported week13's `dare_gain`).
3. Tests validate mathematics, not execution: analytic identities, known optima, residuals,
   convergence on small environments to a stated bar. Every Python test carries a tier marker
   (collection fails otherwise); select through `make test-unit` / `test-integration` /
   `test-validation`, never raw `-m tierN`.
4. Parity bars (STYLE §8): self-framework < 1e-12; cross-framework < 1e-9 at float64. An iterative
   solver is held to its own tolerance (OSQP ~1e-6 with polish) — never claim 1e-9 from ADMM; give
   it an exact rail beside it (W15's KKT solve).
5. A solver that does not reach optimality raises; nothing returns a silent fallback.
6. A figure is produced by a companion script (`--plot`) into
   `guides/web/public/figures/chNN/<slug>.png`, and its caption names the test that pins its
   numbers for that exact run (same parameters as the plot). Add the command to the
   `figures` target in the `Makefile`, so `make figures` regenerates every committed figure.

## 3. Write the chapter

1. Start from `ch01-mdp-dp.mdx` (canonical template) or the latest chapter of the same part.
   Frontmatter: `week`, `part`, `title`, `status` (begin `scaffolded`), `description`,
   `roadmap_lines` (`make fix-roadmap-lines` fills it), `code_path`, `tests_path`, and the minimal
   `provenance:` block (STYLE §1).
2. Copy the `PreReleaseBanner` line from any chapter; it names no week count.
3. Section order (STYLE §1): content sections → "What's next" → Exercises (solutions inline,
   STYLE §7) → Companion code with the exact run command for every language that has a twin.
4. New KaTeX macros go into `guides/web/astro.config.mjs` and STYLE §2 in the same commit; list the
   macros the chapter uses in the comment under the banner.
5. Theorems: `kind=` (not `type=`), explicit `n=`, `id=` in the `thm-…` format; cross-references
   by id.
6. Forward references name a week only after checking `roadmap.md` says that week covers it
   (audit F11 found three wrong ones).
7. Keep every inline `$…$` on one source line (STYLE §13); KaTeX runs in strict mode and
   `make build` fails on a miss.

## 4. Cite just in time

1. Verify each new source when it is cited: DOI through Crossref, or a PDF that resolves. Publisher
   pages behind bot walls return HTTP 202 with no body; cite a DOI or PDF that resolves instead.
2. Attribute only what the source's abstract or text says (audit F12: an unverifiable
   "sub-millimeter" claim was dropped).
3. Add the bib entry to `guides/web/bibliography.bib`, and flip the dossier ledger row
   `unverified → verified` in the same commit. One work, one bibkey: canonicalize collisions first
   (`rawlings2017mpc`).
4. Retag `references/paper_index.md` rows `[in-kb]` when research-kb holds the work.
5. Fill the week's evidence-matrix family in `references/evidence_matrix.md` if it has one.

## 5. Review

Run the five project agents in this order, fix what they find, and re-run any whose area changed:

1. `prose-pedagogy-reviewer` — voice, rigor-first ordering, the DP-bridge hook, margin notes.
2. `chapter-auditor` — STYLE contract and the mechanical gates.
3. `claim-skeptic` — refutes the mathematics; **required before `status: implemented`**.
4. `companion-verifier` — runs the tests, parity, figure and caption claims.
5. `citation-link-auditor` — bibkeys, `<Cite>` resolution, URL freshness.

## 6. Gate, commit, close out

1. `make check` (lint incl. `check-roadmap-lines`, status freshness, full build), the companion
   gates (`make test-unit`, `make test-integration`, `make test-julia` as relevant), then
   `make status-snapshot`.
2. Advance `status:` only to what is true (CLAUDE.md 7-state taxonomy); a survey week with no
   companion is `prose_only`.
3. Commit `feat: Week N — <topic>` (companion-only commits may precede it as
   `feat(<lang>): …`), push, and watch Validate, Tests and Deploy to green.
4. Update `docs/CURRENT_STATUS.md` (narrative; never duplicate `docs/STATUS.md` numbers), log the
   week's decisions in `notes/curriculum_design.md` §6, and update the authoring memory.
5. Mark the week's plan complete and `git mv` it to `docs/plans/archive/` **after** the final
   content edit (a move staged earlier carries stale content).

## Traps seen before

| Trap | Avoidance |
|---|---|
| Editing `roadmap.md` shifts every later chapter's `roadmap_lines` | `make check-roadmap-lines` (in `make lint` and pre-commit); `make fix-roadmap-lines` repairs |
| A hard-coded week count in banners or READMEs goes stale with each chapter | Name no counts; `docs/STATUS.md` is generated |
| `docs/STATUS.md` older than 14 days fails `make check` and CI | `make status-snapshot` at every chapter commit |
| Nightly is disabled by GitHub after 60 days without repo activity | `gh workflow list`; `gh workflow enable Nightly` |
| A local `guides/web/src/pages/index.astro` overrides the scaffold's landing page | There is no `src/pages/`; title and description come from `astro.config.mjs` |
| CI aborting in ~2 s across all jobs is billing, not code | Trust the local gates; check Actions billing |
| Venv interpreters symlinked into a VS Code-snap revision dangle after the snap updates | Point venvs at a non-snap uv Python |
| Torch default threads oversubscribe the 64-core host when suites run concurrently | Run tier3 alone, or with `OMP_NUM_THREADS` pinned |
