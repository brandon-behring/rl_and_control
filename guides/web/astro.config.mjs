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
 *
 * routes.chapters: scaffold auto-injects `/chapters/` index + `/chapters/[...slug]/`.
 * title + description feed the auto-injected `/` landing H1 + lead + <meta description>.
 */
import { defineBookConfig, academicStyle } from '@brandon_m_behring/book-scaffold-astro';

export default await defineBookConfig({
  site: 'https://rl-and-control.brandon-behring.dev',
  title: 'rl-and-control',
  description:
    '28-week guide to reinforcement learning and control theory — from tabular dynamic programming through LQR, MPC, model-based RL, and modern MPC/RL hybrids, organized around dynamic programming as the unifying spine.',
  styles: [academicStyle],
  output: 'static',
  routes: { chapters: true },
});
