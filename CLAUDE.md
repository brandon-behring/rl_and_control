# rl_and_control

Self-educational repo for learning reinforcement learning and control theory from fundamentals,
then exploring their convergence. Implementations, experiments, and a Tufte-style guide.

**Status**: Active learning | **Started**: 2026-03-31

---

## Three-Language Convention

| Language | Purpose | Location |
|----------|---------|----------|
| Python/PyTorch | Standard RL: algorithm reproductions, Gymnasium, SB3 baselines | `experiments/python/` |
| JAX | Brax GPU physics, differentiable MPC, PureJaxRL, vectorized envs | `experiments/jax/` |
| Julia | Control theory: transfer functions, MPC (JuMP), Lyapunov, adaptive control | `experiments/julia/` |

Current coverage: Python covers W1-14; JAX has the `jax/week01` parity exemplar;
Julia covers `julia/week11-13` (B1 backfill) and `week15` (W15 is Julia-first). The
remaining JAX/Julia units are Track 2 backfill B2-B5 in `roadmap.md` §Execution Model.
Current state: `docs/CURRENT_STATUS.md`.

## Hardware Constraints

- **CPU**: 64-core AMD Threadripper 3990X
- **RAM**: 128 GB (the system reports 123.6 GiB)
- **GPU**: RTX 2070S 8GB (a 24 GB card such as the RTX 3090 is not acquired; no date set)
- **Sweet spot**: Tabular RL, state-based continuous control (MuJoCo/Brax), small world models
- MPC solvers and Julia work are CPU-only (leverage 64 cores)
- DreamerV3 on Atari is tight on 8GB; pixel-based world models ideally want 24GB

## Key Resources

- **Roadmap**: `roadmap.md` (28-week curriculum plan — **start here**)
- **Current status**: `docs/CURRENT_STATUS.md` (canonical narrative status — read second)
- **Design rationale**: `notes/curriculum_design.md` (why this ordering; week→capstone matrix)
- **Deferred scope**: `docs/plans/active/DEFERRED_IDEAS.md` (what's deliberately not happening, and why)
- **Audits**: `audits/` (current canonical: `2026-12-05_stall_reality_audit.md`)
- **Paper index**: `references/paper_index.md` (~344 papers, 20 sections: 16 core, 3 elective, 1 proposed)
- **Week briefs**: `references/briefs/` (Weeks 16-28: claim, core, exact numbers with a script that
  recomputes them, sources, statements to avoid)
- **Books**: `references/books_to_acquire.md` (free + owned texts with ISBNs and URLs; no purchase outstanding)
- **Courses**: `references/courses.md` (free online courses with links)
- **Upstream repos**: `references/upstream_repos.md` (~60 repos in 14 categories, 4-role taxonomy)
- **Evidence matrix**: `references/evidence_matrix.md` (10 method family worksheets)
- **Synthesis notes**: `notes/rl_mpc_synthesis.md` (inspiration document)

## Curriculum Structure

Sequential: RL foundations (W1-10) → Control theory (W11-18) → Convergence (W19-28)

**Primary readings**:
- Part I: Sutton/Barto + Bertsekas "A Course in RL" (dual-track)
- Part II: Astrom/Murray → Lewis/Vrabie/Syrmos → Rawlings/Mayne/Diehl → Astrom/Wittenmark
- Part III: Bertsekas RL+OC + convergence papers

## Companion Repo

**post_transformers** (`~/Claude/post_transformers/`): SSM/Mamba curriculum.
Bridge point: Week 24 (SSM world models — Drama, R2I, S4WM).
Shared notation where applicable. Both repos query the same research-kb MCP instance.

## Platform Integration

**Hub**: `~/Claude/lever_of_archimedes/` (hub-and-spoke architecture)

### Hub Pattern References
- Git commits: `~/Claude/lever_of_archimedes/patterns/git.md`
- Testing: `~/Claude/lever_of_archimedes/patterns/testing.md`
- Sessions: `~/Claude/lever_of_archimedes/patterns/sessions.md`

### Research-KB Integration (MCP)
- `research_kb_search` — query papers and concepts
- `research_kb_audit_assumptions` — track causal claims
- `research_kb_citation_network` — explore paper relationships
- Search **without** a domain filter: the textbooks are filed under `reinforcement_learning`, but
  most of the arXiv papers under another domain
- Judge hits by title or arXiv id, not by rank, and check that the source has text. A miss is not
  evidence of absence: try other wording, then `research_kb_search` with `use_expand=false`

## Development Standards

### Code Style
- **Python**: Black formatter, 100-char lines, type hints required
- **JAX**: Same as Python + explicit PRNG key threading
- **Julia**: SciML formatting, 92-char lines, immutability by default

### Testing
- Real tests only, no stubs
- Coverage: 80%+ modules, 60%+ scripts
- Tests must validate mathematical correctness (not just "runs without error")
- RL tests: verify convergence on simple environments, not just "policy runs"
- **Tier taxonomy** (enforced at collection in `experiments/conftest.py`; every
  companion test must carry a tier marker, or collection fails):

| Tier | Definition | Budget | Gate |
|------|-----------|--------|------|
| tier1 | pure logic/shapes/analytic identities | <100ms | `make test-unit` (pre-commit) |
| tier2 | deterministic small-env convergence, seeded | <60s | `make test-integration` (pre-push, CI) |
| tier3 | stochastic training to a measured bar, fixed seeds | <5min | `make test-validation` (nightly) |
| tier4 | replication/benchmark, multi-seed stats | <30min | weekly CI lane |

- Markers compose (module tier1 + per-test tier3), so gates exclude higher
  tiers explicitly — always select through the make targets, not raw `-m tierN`.
- Cross-language parity bar (STYLE.md §8): self-framework < 1e-12;
  cross-framework < 1e-9 at float64 (JAX must enable x64). `gpu`-marked tests
  auto-skip without CUDA.
- Julia suites: `make test-julia` (shared env `experiments/julia/Project.toml`,
  committed Manifest).

## Guide & Quality Tooling

The guide is an Astro/MDX academic book at `guides/web/` (built on
`@brandon_m_behring/book-scaffold-astro`, academic profile). Authoring
conventions live in the top-level `STYLE.md`. The legacy LaTeX guide is archived
under `guides/chapters-latex-archive/` (notation reference only).

- **Build/dev**: `cd guides/web && npm ci && npm run dev` (→ localhost:4321); `npm run build` for static.
- **Repo gates**: `make check` (guide: lint + status staleness + build), mirrored in pre-commit and CI (`validate.yml`); `make test-unit`/`test-integration` (companions), mirrored in pre-commit/pre-push and CI (`tests.yml`; tier3 daily + full weekly in `nightly.yml`). CI installs Python from `uv.lock` with the CPU torch wheel (`scripts/ci-install-python.sh`) and fails if the result differs from the lock. `make figures` regenerates every committed guide figure.
- **Deploy**: ACTIVE since 2026-06-11 — `deploy.yml` pushes `guides/web` content changes to Cloudflare Workers via the reusable `deploy-workflows@v2.0.2` → `rl-and-control-guide.brandon-behring.dev` (pre-release banner site-wide). Cloudflare secrets and the custom domain are set up (done 2026-06-11).
- **Status**: `docs/STATUS.md` is auto-generated by `scripts/generate-status.mjs` (`make status-snapshot`); never hand-edit. `make status-check` fails if it is >14 days stale. Narrative status is hand-edited in `docs/CURRENT_STATUS.md`; the two must not duplicate each other's numbers.
- **Review subagents** (`.claude/agents/`): chapter-auditor, citation-link-auditor, companion-verifier, prose-pedagogy-reviewer, claim-skeptic (adversarial math-claim review before a chapter's `status:` advances to `implemented`).

### Status taxonomy (7-state)

`roadmap.md` is the canonical 28-week syllabus (the curriculum *plan*).
`docs/STATUS.md` tracks chapter *reality* using the 7-state taxonomy below
(set in each chapter's `status:` frontmatter; all 28 weeks begin `planned`):

| State | Meaning |
|-------|---------|
| `implemented` | Prose + exercises + companions authored, audited, gate-green |
| `chapter_only` | Prose authored; companions/exercises deferred |
| `reading_only` | Reading checklist / pointer only; no original prose |
| `prose_only` | Prose authored, companions intentionally omitted |
| `code_only` | Companions authored, chapter still WIP |
| `scaffolded` | Skeleton file with frontmatter + outline, no real content |
| `planned` | No chapter file yet, or stub only |

## Guardrails

- This is a learning repo — the `/rapid-prototyping` skill's mode is appropriate
- Experiments producing publishable results should go through the `/refactoring-code` skill
- Never commit large model checkpoints, datasets, or D4RL data
- Papers and books live in research-kb, not here
- PDFs are gitignored; paths recorded in `books_to_acquire.md`

## Known Issues

| Issue | Workaround |
|-------|------------|
| Papers in separate repo | Use `references/paper_index.md` for cross-references |
| research-kb query expansion can inject off-domain synonyms (2026-12-05: an MPC query was expanded to instrumental-variable terms, an MDP query to RAG terms) | Prefer `research_kb_fast_search` or pass `domain=reinforcement_learning`; judge hits by title, not rank |
| Guide migrated to Astro/MDX | `guides/web/` is the active surface (academic preset); LaTeX archived under `guides/chapters-latex-archive/`. Chapter progress auto-tracked in `docs/STATUS.md`. |
| GPU VRAM limit (8GB) | State-based variants first; pixel-based work deferred until a 24 GB card exists (none acquired; no date) |
| Resolved acquisition issues (W10 robotics papers incl. HIL-SERL `[in-kb]`, W14 texts + MinerU venv, W19 Bertsekas holdings) | Full ledger preserved verbatim in `audits/archive/2026-06-11_roadmap_reality_audit.md` §Resolved Known-Issues; do not re-litigate here. |
