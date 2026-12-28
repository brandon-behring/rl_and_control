# Tabular DP — Foundations & Canonical Theory

Mirror of dossier file `01_foundations_and_canon.md`. Synthesis entries
preserve the dossier's anchor scheme (A1./A2./A3./A4.) and add a
factual 5-bullet block per entry.

## A1. Bellman & the principle of optimality

- **Dynamic Programming** — Bellman (Princeton University Press, 1957).
  - **Source:** https://archive.org/details/dynamicprogrammi0000bell
  - **Code:** —
  - **Mechanism:** Defines dynamic programming as a method for sequential decision optimization. Introduces the recursion that bears Bellman's name and frames the optimization in terms of value functions of intermediate states.
  - **Result:** States the principle of optimality (an optimal policy has the property that, whatever the initial state and decision, the remaining decisions form an optimal policy from the resulting state) and the Bellman equation as its mathematical expression. The foundational text of DP.
  - **Status:** Verified; (no widely-known repo). Internet Archive scan; Princeton UP page at https://press.princeton.edu/books/paperback/9780691146683/dynamic-programming.

## A2. Markov-decision-process formalism & policy iteration

- **Dynamic Programming and Markov Processes** — Howard (MIT Press, 1960).
  - **Source:** https://gwern.net/doc/statistics/decision/1960-howard-dynamicprogrammingmarkovprocesses.pdf
  - **Code:** —
  - **Mechanism:** Combines Bellman's DP with the Markov-process formalism to define controlled stochastic decision processes. Develops policy evaluation as a system of linear equations and policy improvement as a greedy operation over expected one-step returns.
  - **Result:** Introduces policy iteration: alternate exact policy evaluation with greedy policy improvement until the policy stops changing. For finite MDPs, terminates in finite iterations. Defines the MDP-as-we-know-it.
  - **Status:** Verified; (no widely-known repo); (uncertain venue) — gwern.net is a third-party mirror of the MIT Press text.

- **Markov Decision Processes: Discrete Stochastic Dynamic Programming** — Puterman (Wiley-Interscience, 1994).
  - **Source:** https://onlinelibrary.wiley.com/doi/book/10.1002/9780470316887
  - **Code:** —
  - **Mechanism:** The standard rigorous reference on finite-state, discrete-time MDPs and their solution methods. Unifies value iteration, policy iteration, and modified policy iteration under common notation; develops convergence proofs from contraction-mapping theory.
  - **Result:** Canonical theoretical reference; the notation used by Puterman is the one most subsequent DP/MDP literature inherits. Includes the modified policy iteration proofs and the standard treatment of average-cost MDPs.
  - **Status:** Verified; (no widely-known repo).

## A3. Graduate text & modern theoretical treatment

- **Dynamic Programming and Optimal Control, Vol. I (4th Edition)** — Bertsekas (Athena Scientific, 2017).
  - **Source:** http://www.athenasc.com/dpbook.html
  - **Code:** —
  - **Mechanism:** Graduate text on modelling and finite-horizon DP, deterministic and stochastic, with an introduction to infinite-horizon problems.
  - **Result:** Covers the DP algorithm, linear-quadratic problems, imperfect state information, rollout and model predictive control. The analysis with contraction mappings and the asynchronous algorithms are in Vol. II (4th edition, 2012), Chapters 1 and 2. The standard graduate reference outside the AI/RL community.
  - **Status:** Verified; (no widely-known repo).

## A4. Pedagogical canon — textbook & lecture series

- **Reinforcement Learning: An Introduction (2nd Edition)** — Sutton & Barto (MIT Press, 2018).
  - **Source:** http://incompleteideas.net/book/the-book-2nd.html
  - **Code:** —
  - **Mechanism:** Frames RL as a unified design space spanning model-free (MC, TD) and model-based (DP) methods. Chapter 4 covers tabular DP including value iteration, policy iteration, and the GPI framing.
  - **Result:** The canonical RL textbook; widely the entry point for graduate RL students. Defines the GPI diagram (the standard visual unification of VI and PI) and treats Howard's policy iteration explicitly as a special case of GPI.
  - **Status:** Verified; (no widely-known repo). Open online via the authors' own page; PDF and HTML chapter-by-chapter.

- **UCL Course on Reinforcement Learning** — Silver (UCL lecture notes & video series, 2015).
  - **Source:** https://davidstarsilver.wordpress.com/teaching/
  - **Code:** —
  - **Mechanism:** A 10-lecture introduction to RL widely used as a self-study reference. Lectures 2-3 cover MDPs and DP respectively; whiteboard-style derivations of VI and PI.
  - **Result:** The most-cited online RL course of the deep-RL era. Pairs Sutton & Barto's text with derivation-style exposition; standard companion for first-time RL learners.
  - **Status:** Unverified; (no widely-known repo); (uncertain venue) — institutional teaching page rather than a published video venue.
