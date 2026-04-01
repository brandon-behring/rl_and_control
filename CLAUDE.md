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

## Hardware Constraints

- **CPU**: 64-core AMD Threadripper 3990X
- **RAM**: 256 GB
- **GPU**: RTX 2070S 8GB (planning RTX 3090 upgrade Q2-Q3 2026)
- **Sweet spot**: Tabular RL, state-based continuous control (MuJoCo/Brax), small world models
- MPC solvers and Julia work are CPU-only (leverage 64 cores)
- DreamerV3 on Atari is tight on 8GB; pixel-based world models ideally want 24GB

## Key Resources

- **Roadmap**: `roadmap.md` (28-week curriculum — **start here**)
- **Paper index**: `references/paper_index.md` (~125 papers, 15 thematic sections)
- **Books**: `references/books_to_acquire.md` (14 free + 11 to buy, with ISBNs and URLs)
- **Courses**: `references/courses.md` (free online courses with links)
- **Upstream repos**: `references/upstream_repos.md` (~30 repos, 4-role taxonomy)
- **Evidence matrix**: `references/evidence_matrix.md` (10 method family worksheets)
- **Synthesis notes**: `notes/rl_mpc_synthesis.md` (inspiration document)
- **Transfer assessment**: `notes/phd_transfer_assessment.md` (incremental learning journal)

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
- Future domains: `reinforcement_learning` + `control_theory` (deferred)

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

## Guardrails

- This is a learning repo — `/prototype` mode is appropriate
- Experiments producing publishable results should be `/refactor`ed
- Never commit large model checkpoints, datasets, or D4RL data
- Papers and books live in research-kb, not here
- PDFs are gitignored; paths recorded in `books_to_acquire.md`

## Known Issues

| Issue | Workaround |
|-------|------------|
| Papers in separate repo | Use `references/paper_index.md` for cross-references |
| Embed daemon not deployed | research-kb search uses FTS5-only fallback |
| Guide build (stub chapters) | Only uncommented chapters compile; others use `\wip` |
| GPU VRAM limit (8GB) | State-based variants first; pixel-based deferred until 3090 |
| W10 unblocked (preprints found) | All 5 robotics papers acquired: Lee/Miki/Radosavovic on arXiv, Kaufmann/Degrave Nature open-access. Luo 2025 (HIL-SERL) still needed. |
| W14 blocked (2 textbooks) | Khalil Nonlinear Systems (~$90) + Slotine/Li (~$50). Buy before reaching W14. |
| W19/W22 partial (Bertsekas RL+OC) | Only 2019 draft of Vol I present. Full edition Vol I (~$90) + Vol II (~$90) needed. |
