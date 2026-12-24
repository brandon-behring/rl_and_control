// @ts-check
/**
 * astro.config.mjs — book-scaffold-astro consumer config (v4 API).
 *
 * rl_and_control guide: standalone academic-preset book (own deploy identity).
 * The sibling formal RL guide at mathematical.brandon-behring.dev/reinforcement-learning/
 * is a separate, narrower reference — this book is the broader RL+control+convergence
 * curriculum.
 *
 * styles: academicStyle ships Theorem/Lemma/Cite/XRef/Figure + KaTeX + Tufte
 * typography, plus the default macro library (state-space macros included).
 * Per the upstream-first protocol, RL/control-specific KaTeX macros are added to
 * katexMacros only as Week-N content surfaces a missing one (lean-starter; see STYLE.md).
 * The Week-1 RL set (\policy, \valuefn, \bellman, …) is wired below; control
 * macros (\lqrgain, \riccati, …) follow when Part II (W11+) first needs them.
 *
 * routes.chapters: scaffold auto-injects `/chapters/` index + `/chapters/[...slug]/`.
 * title + description feed the auto-injected `/` landing H1 + lead + <meta description>.
 */
import { defineBookConfig, academicStyle } from '@brandon_m_behring/book-scaffold-astro';

export default await defineBookConfig({
  // `-guide` suffix per the brandon-behring.dev subdomain convention: this repo
  // holds research code AND the book, so the book surface takes the semantic
  // suffix (post_transformers precedent).
  site: 'https://rl-and-control-guide.brandon-behring.dev',
  title: 'rl-and-control',
  // The sidebar brand's second line; without it the scaffold prints its
  // placeholder "A scaffold-astro book" (audit 2026-12-05 F4).
  subtitle: 'Reinforcement learning and control, unified by dynamic programming',
  description:
    '28-week guide to reinforcement learning and control theory — from tabular dynamic programming through LQR, MPC, model-based RL, and modern MPC/RL hybrids, organized around dynamic programming as the unifying spine.',
  styles: [academicStyle],
  // Per-kind theorem counters (Theorem 1.1, Definition 1.1, … each its own
  // sequence within a chapter), the numbering STYLE.md §13 fixed while n= was
  // manual. Scaffold ≥4.18 auto-numbers id'd theorems from labels.json and
  // defaults to one shared counter, which renumbers every chapter.
  numberStyle: 'per-kind',
  // <CodeRef>/<CodeBlock> link here. Scaffold 4.11 fell back to a hardcoded
  // post_transformers repo, so every code link on the site pointed at the wrong
  // repository (audit 2026-12-05 F30); 5.x fails the build instead of guessing.
  githubRepo: 'brandon-behring/rl_and_control',
  githubBranch: 'main',
  // RL macros (Week 1+). Semantic names, shallow-merged over the academic
  // preset's base library — which already ships \E \R \argmax \norm \tr … so we
  // do NOT redefine those, with one exception (\statevec, last entry below).
  // KaTeX runs strict:'error': every macro a chapter
  // uses must resolve here or in the base set, else the build fails. See
  // STYLE.md §2 for the table and the upstream-first / lean-add discipline.
  katexMacros: {
    '\\policy': '\\pi', // policy π
    '\\valuefn': 'v', // state-value (true); write \valuefn_\policy
    '\\qfn': 'q', // action-value (true); write \qfn_\policy
    '\\optvaluefn': 'v_{*}', // optimal state-value v_*
    '\\optqfn': 'q_{*}', // optimal action-value q_*
    '\\bellman': '\\mathcal{T}', // Bellman expectation operator; write \bellman^\policy
    '\\bellmanopt': '\\mathcal{T}^{*}', // Bellman optimality operator 𝒯*
    '\\discount': '\\gamma', // discount factor γ
    '\\statespace': '\\mathcal{S}', // state space 𝒮
    '\\actionspace': '\\mathcal{A}', // action space 𝒜
    '\\reward': 'r', // reward r
    '\\transition': 'p', // dynamics p(s′,r∣s,a)
    '\\defeq': '\\doteq', // "is defined as" (matches sibling exemplar)
    '\\advantage': 'A', // advantage function (Week 7+); write \advantage^\policy
    '\\return': 'G', // return G_t (Week 7+)
    '\\ctrbmat': '\\mathcal{C}', // controllability matrix [B AB … Aⁿ⁻¹B] (Week 12)
    '\\obsvmat': '\\mathcal{O}', // observability matrix [C; CA; …; CAⁿ⁻¹] (Week 12)
    '\\lqrgain': 'K', // LQR feedback gain K, u = -Kx (Week 13)
    '\\riccati': 'P', // Riccati / cost-to-go matrix P (Week 13)
    '\\costtogo': 'J', // optimal cost-to-go / cost functional J (Week 13)
    '\\hamiltonian': '\\mathcal{H}', // Hamiltonian ℋ (Week 13)
    '\\horizon': 'N', // finite-horizon length N (Week 13)
    '\\lyap': 'V', // Lyapunov function V (Week 14)
    '\\liederiv': '\\mathcal{L}', // Lie derivative ℒ_f h (Week 14)
    '\\classK': '\\mathcal{K}', // class-𝒦 comparison functions, for ISS (Week 14)
    '\\xset': '\\mathcal{X}', // state constraint set 𝒳 (Week 15)
    '\\uset': '\\mathcal{U}', // input constraint set 𝒰 (Week 15)
    '\\termset': '\\mathcal{X}_f', // terminal constraint set 𝒳_f (Week 15)
    '\\mpcvalue': 'V_N', // MPC value function / optimal N-horizon cost (Week 15)
    // Override: the base library prints \statevec as a bold h, the hidden state of an
    // SSM layer. In this book the state is x (STYLE.md §13).
    '\\statevec': '\\boldsymbol{x}',
  },
  // Tables in MDX need GitHub-flavored Markdown. @astrojs/mdx 5.0.6 takes this flag
  // from the Astro config, and Astro 6.4 leaves it unset by default, so tables were
  // printed as text (book-scaffold-astro#241). Astro logs a deprecation notice for it.
  markdown: { gfm: true },
  output: 'static',
  routes: { chapters: true },
});
