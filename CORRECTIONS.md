# Corrections

This file records statements in the reference lists, notes and planning files of this repository that were wrong, what replaced them, and the evidence. Living documents are corrected in place and do not say so. Their history is kept here.

Two kinds of errors are not recorded here:

- Dated records are not edited, even where a statement in them is wrong. These are the audits in `audits/`, the archived plans, and the paragraphs on audit rounds in the READMEs of the dossiers.
- Corrections to Chapters 1 to 15 are in `audits/2026-12-24_math_audit_ch01-15.md`.

How to read an entry:

- **Was** gives the old text and **Now** the new text. Words between curly quotation marks “…” are copied exactly, so you can search for them in the raw text; where a table shows `\|`, search for `|`. The rest is a short form.
- **Evidence** names the source or the calculation, and what caught the error.
- **Files** lists the changed files that held the old text.
- The essay is `notes/rl_mpc_synthesis.md`, the index is `references/paper_index.md`, the evidence matrix is `references/evidence_matrix.md`, and dossier 08, for example, is the folder in `references/dossiers/` whose name begins with 08.

New corrections go into a new batch above the older ones. Their numbers continue from the last one, and no number is used twice.

## Never reintroduce

These are the wrong forms that a careful writer could easily write again.

- **Wrong:** LQR has the gain margin [1/2, ∞) and the phase margin 60°, with no condition named. **Right:** the margins (1/2, ∞) and 60° hold in continuous time with full state; in discrete time the guaranteed gain range is smaller, depends on the plant and the weights, and can be arbitrarily narrow (C2).
- **Wrong:** an LQG loop can be stable at one gain only. **Right:** a stable loop stays stable on an open interval of gains; LQG guarantees no minimum size for that interval (C2).
- **Wrong:** Gros and Zanon prove that RL tuning makes MPC with a wrong model optimal. **Right:** they prove that suitable costs exist, built from V* and Q*; no method is guaranteed to find them (C1).
- **Wrong:** an accurate model is sufficient but not necessary for optimal control. **Right:** the exact transition distribution is sufficient; a small prediction error is neither sufficient nor necessary (C3).
- **Wrong:** Bertsekas's Newton interpretation holds only for LQR, or its fast rate is proved for nonlinear MPC. **Right:** policy iteration is Newton's method for every discounted problem with bounded costs, but the superlinear rate is proved class by class (C4).
- **Wrong:** MPC is impractical above a certain number of states. **Right:** there is no such threshold; the cost depends on structure, horizon, sampling rate and solver (C26).
- **Wrong:** a HiPPO or SSM state is a sufficient statistic like the state of a Kalman filter. **Right:** it compresses the past; a sufficient statistic depends on a plant model and concerns the future (C5).
- **Wrong:** the field agrees that models should be learned for decisions, not for prediction. **Right:** there is no consensus, maximum likelihood is still the usual method, and the measured gains are uneven (C33).
- **Wrong:** Bar-Shalom and Tse (1974) split the optimal control into nominal control, caution and probing. **Right:** in 1976 they split the expected cost-to-go into a deterministic, a caution and a probing part (C6).
- **Wrong:** arXiv:1406.2199 is *Deterministic Policy Gradient Algorithms*. **Right:** it is a paper on video recognition; the policy gradient paper is PMLR 32(1):387–395 and has no arXiv version (C132).
- **Wrong:** arXiv:1804.02717 is the dynamics randomization paper of Peng et al. **Right:** it is DeepMimic; the dynamics randomization paper is arXiv:1710.06537 (C102, C132).
- **Wrong:** *Adaptive Control: Stability, Convergence, and Robustness* is by Ioannou and Sun. **Right:** it is by Sastry and Bodson (1989); Ioannou and Sun wrote *Robust Adaptive Control* (1996) (C115).
- **Wrong:** *Reinforcement Learning and Optimal Control*, Vol. I and Vol. II. **Right:** that book is one volume (2019); the two-volume work is *Dynamic Programming and Optimal Control* (C116).
- **Wrong:** Brax is the engine for new JAX work. **Right:** it has been unmaintained since 2026-12-05; use MuJoCo MJX or an environment written in this repository (C117).
- **Wrong:** search research-kb, the literature database named in `CLAUDE.md`, with `domain=reinforcement_learning`. **Right:** search without a domain filter, because most of the arXiv papers are filed under another domain (C118).
- **Wrong:** proper value equivalence gives the smallest class of models. **Right:** it gives the largest class that still guarantees optimal planning (C7).
- **Wrong:** the MBPO bound justifies short model rollouts. **Right:** taken literally, the bound is best without model rollouts (k = 0); short rollouts rest on measured model error (C8).
- **Wrong:** CQL gives a lower bound for every Q-value. **Right:** the version in use bounds the state value from below, not each Q-value (C10).
- **Wrong:** RL beat a production MPC controller on the real Digit robot. **Right:** the comparison was made in the manufacturer's simulator, with a native controller that the paper does not identify as MPC (C25).
- **Wrong:** the DQN paper of 2013 introduced the target network. **Right:** it used experience replay only; the target network came with the paper of 2015 (C78).

## Batch of 2026-12-24

In December 2026 the reference lists, the essay, the evidence matrix and the dossiers were compared with their sources. The cited papers were read in full or at the place that the entry names, and an entry says so where only an abstract or a title was available. Every arXiv number, DOI and link in a corrected row was opened, and title and authors were compared. Numbers marked as computed come from calculations made for this check. New rows, new papers and new reading advice are additions, and they have no entry. Changed counts, dates of the last update and relative links have none either.

The entries stand in groups, and in each group the more important ones come first:

- C1 to C23: theorems and definitions
- C24 to C44: comparisons of RL and MPC, and solvers
- C45 to C77: other claims of the essay
- C78 to C114: what single papers show
- C115 to C131: books, software, hardware and the state of the lists
- C132 to C140: bibliographic details, in one table per file or dossier
- C141 to C143: a command that does not run, and two statements that the audit of Chapter 8 found
- C144 to C153: smaller statements about single papers and tools, in one table per dossier or file

### C1 — Gros and Zanon prove that suitable costs exist, not that learning finds them

**Was:** “provided its parameters (cost weights, constraint bounds, model parameters) are tuned via RL”; “By adjusting these parameters to minimize Bellman error, the MPC policy becomes optimal even with incorrect dynamics” (essay). “even when its dynamics model is structurally wrong, provided the parameters are tuned by RL.” (dossier 08). “inside the MPC is wrong, provided cost/model parameters are tuned to”; “by absorbing model mismatch into tuned cost and constraint parameters.”; “parameters are tuned by Q-learning / policy gradient to minimize Bellman residual on real-system trajectories.”; “Proves RL-tuned MPC can reach the optimal policy of the real system even with a wrong model.” (dossier 08).

**Now:** “They prove that for any model, wrong or not, there are a stage cost and a terminal cost for which the finite-horizon problem, minimized over feedback policies, returns the **true optimal policy and value functions**”, on the states from which V* stays finite in expectation along the model's trajectories under the optimal policy. The stage cost is Q* − γE[V*], with the expectation taken under the model, and the terminal cost is V*, so both are built from the solution of the real problem. Learning enters afterwards, “without a guarantee of finding the best parameters”.

**Evidence:** Gros and Zanon (2020), arXiv:1904.04152, Theorem 1. The paper says that a parameter with this property “is clearly not guaranteed to exist, and does not exist in most non-trivial practical cases” (v1, p. 5), and that the learning methods “yield no guarantee to find the global optimum of the parameters”. Zanon and Gros, arXiv:1906.04005, p. 10, say the same of Q-learning. Caught by comparing the sentences with the theorem.

**Files:** `notes/rl_mpc_synthesis.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/01_rl_tuned_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/01_rl_tuned_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/research_plan.md`

### C2 — The LQR margins hold in continuous time only, and no loop is stable at one gain only

**Was:** “guarantees ($[\tfrac12,\infty)$ gain, $60^\circ$ phase margin) are *full-state* and” (evidence matrix). “has NO guaranteed margins — flag any prose implying otherwise).” (the reviewer's checklist, which had no item for the two errors of this entry).

**Now:** “guarantees (gain margin $(\tfrac12,\infty)$, $60^\circ$ phase margin) hold in” continuous time with full state. In discrete time the guaranteed range depends on the plant and can be arbitrarily narrow; with one input it is “$(\tfrac1{1+s},\tfrac1{1-s})$, $s^2=R/(R+B^\top PB)$”. The checklist now names both errors, the second as “"stable only at one gain"”.

**Evidence:** Lewis, Vrabie and Syrmos, *Optimal Control*, section 9.5, derive the margins for the continuous-time loop. Counterexample in discrete time: for x⁺ = 2x + u with Q = R = 1 the loop is stable only for gain factors between 0.618 and 1.854, and the factor 1/2 gives the closed loop 1.191. The end point 1/2 also fails in continuous time when Q is only semidefinite: A = [[1,1],[2,1]], B = (1,1)ᵀ, Q = diag(1,0) and R = 1 give K = (3,2), and A − BK/2 has the eigenvalue 0. A stable loop stays stable on an open set of gains: on Doyle's plant the LQG loop with weights and noise of 10⁶ is stable for factors between 0.9990 and 1.000001, a very small interval but not a point. All four were computed, and computed again when this entry was written. Caught by testing the stated margins on small plants, first in discrete time.

**Files:** `.claude/agents/claim-skeptic.md`, `references/evidence_matrix.md`

### C3 — The exact distribution is sufficient; an accurate model in general is not

**Was:** “Gros and Zanon provide the theoretical explanation: model accuracy is *sufficient* but not *necessary* for optimal control.”; “it proves that model accuracy is sufficient but not necessary, demolishing a core assumption of both”; “## 3. Gros and Zanon's result undermines both camps' assumptions”; “demolishing the "you need a good world model" assumption”

**Now:** “The exact transition distribution, planned with exactly, is *sufficient* but not *necessary* for optimal control”; “An accurate mean model is not sufficient in general, and a small one-step or open-loop error is neither sufficient nor necessary”; “## 3. Gros and Zanon: a modified cost can compensate for a wrong model”

**Evidence:** The theorem of C1 shows that accuracy is not necessary; it does not show that accuracy suffices. Åström and Murray, *Feedback Systems*, Example 13.2: two plants have nearly equal step responses, but under unit feedback one is stable for every gain and the other is unstable above 84.05 (recomputed). A model with the exact mean loses 21.7% on the battery example of arXiv:2501.06086, and costs 0.271 against an optimum of 0.028 on the constrained plant of arXiv:1904.04152 (computed). Skelton (1989) stated the principle for control design. Caught by looking for the missing half of the proof.

**Files:** `notes/rl_mpc_synthesis.md`

### C4 — Bertsekas's Newton interpretation is an identity in general; the fast rate is proved class by class

**Was:** “holds rigorously only for LQR; its extension to general nonlinear systems rests on abstract DP machinery that no independent group has verified”; “its extension to nonlinear systems requires unverified abstract DP machinery”; “## 1. Bertsekas's Newton's method interpretation is elegant but narrowly proven”

**Now:** “is an exact identity for every discounted Markov decision process with bounded costs, but the superlinear rate that makes it useful is proved only class by class”; “No theorem found by December 2026 proves a superlinear rate for the closed-loop loss of nonlinear constrained undiscounted MPC. Bounds without such a rate exist for that class”

**Evidence:** Bertsekas proves the scalar Riccati case and a local quadratic rate for finitely many states and controls (*Lessons from AlphaZero*, section 4.4 and Appendix A). Independent proofs: Gargiani et al. (2022), doi:10.1109/LCSYS.2022.3181213, Proposition 3.5 (finite processes); Santos and Rust (2004), doi:10.1137/S0363012902399824, Theorems 5.7 to 5.12 (a discretized growth model); Duan and Wainwright (2024), arXiv:2401.05233, Theorem 1; Ito, Reisinger and Zhang (2021), doi:10.1007/s10208-020-09460-1; Gomes et al. (2026), arXiv:2611.15678, Theorems 3.1 and 3.2; Li et al. (2023), doi:10.1016/j.ifacol.2023.10.1133, Lemma 9 (LQR). Bounds without a superlinear rate: Grüne (2019), doi:10.1007/978-3-319-77489-3_2, Proposition 6 and Theorem 9. The rate is not automatic: the essay gives a discounted problem on the circle for which it fails in the sup norm. Caught by a literature search for proofs by other authors.

**Files:** `notes/rl_mpc_synthesis.md`

### C5 — A HiPPO state compresses the past; it is not a sufficient statistic in Kalman's sense

**Was:** “optimally summarizes the entire history — directly analogous to the sufficient statistic property of Kalman filter states”

**Now:** “That is optimal compression of the past, not a sufficient statistic in Kalman's sense, which depends on a plant model and concerns the future.”

**Evidence:** The HiPPO state holds the coefficients of the best polynomial approximation of the input history (Gu et al., 2020). The Kalman state fixes the distribution of all future outputs of a given plant. Computed on the spring of Chapter 11 (natural frequency √2, damping ratio 0.141, sample time 0.1, unit input noise, measurement noise of variance 10⁻³; the error is the mean squared one-step prediction error): a two-state HiPPO memory with the best linear readout has an error 2.3% above that of the Kalman filter at the best step size, and 2740% above it at step size 0.01. Caught by computing the error of both filters on one plant.

**Files:** `notes/rl_mpc_synthesis.md`

### C6 — Caution and probing are terms of the cost-to-go, not parts of the control

**Was:** “decomposed optimal control into three components: **nominal control** (certainty-equivalent exploitation), **caution** (reduce effort under uncertainty), and **probing** (inject excitation for learning)”; “This decomposition directly parallels RL's framework but is more principled”

**Now:** “Bar-Shalom and Tse split the approximate expected cost-to-go into a **deterministic** part, a **caution** part (reduce effort under uncertainty), and a **probing** part (inject excitation for learning).” This is in a paper of 1976. The 1974 paper “studied when a control has a dual effect, that is, when it changes not only the state but also the uncertainty about the state.” Its theorem on certainty equivalence is false in one direction: “Derpich and Yüksel (*IEEE TAC* 68(2):1259–1266, 2023) refuted the "only if" by a counterexample.”

**Evidence:** Bar-Shalom and Tse (1976), *Annals of Economic and Social Measurement* 5(3):323–337, equations (2.25) and (3.7), https://www.nber.org/chapters/c10483. Derpich and Yüksel (2023), doi:10.1109/TAC.2022.3151189. Caught by looking for the split in the 1974 paper, where it does not occur.

**Files:** `notes/rl_mpc_synthesis.md`

### C7 — Proper value equivalence weakens the requirement and gives the largest class, not the smallest

**Was:** “Strengthens VE by requiring equivalence to hold for *all* value functions”; “class is the smallest model class that guarantees correct planning across any policy” (dossier 09). “VE for all value functions, not just a chosen class”; “VE that holds for *all* value functions, not just a restricted class.” (its index and glossary).

**Now:** “Takes the order of equivalence to infinity: a model is properly equivalent for a policy set Π when every π in Π has the same value function in the model as in the environment.” The class for all deterministic policies is the “largest one guaranteed to give optimal planning.”

**Evidence:** Grimm et al. (2021), arXiv:2106.10316v2: the classes grow with the order of equivalence, and without further information the class for all deterministic policies “is in fact the largest possible VE class that is guaranteed to yield optimal performance”. Equivalence of order one for all policies and all functions leaves only the true model. Caught by reading the definitions.

**Files:** `references/dossiers/09_decision_aware/agent_index/03_value_equivalence_theory.md`, `references/dossiers/09_decision_aware/agent_index/README.md`, `references/dossiers/09_decision_aware/dossier/03_value_equivalence_theory.md`

### C8 — The MBPO bound does not guarantee monotonic improvement with model rollouts

**Was:** “MBPO: short model rollouts branching from real data; monotonic improvement guarantee” (index). “Provides a monotonic-improvement bound that scales linearly with k rather than quadratically with the effective horizon, justifying the branched-rollout heuristic and giving "when to trust your model" a formal handle.” (dossier 07).

**Now:** “Improvement is guaranteed only when the model return rises by more than a worst-case penalty, and that bound, taken literally, is best at k = 0; short rollouts rest on measured model generalisation” (index). The dossier adds that each bound keeps a 1/(1−γ)² term and that a second bound, “error measured under the current policy, has its best k above 0 when that error is small enough.”

**Evidence:** Janner et al. (2019), arXiv:1906.08253v3, Theorems 4.1 to 4.3: “taken literally, this lower bound is maximized when k = 0, corresponding to not using the model at all.” Caught by reading the theorems.

**Files:** `references/paper_index.md`, `references/dossiers/07_model_based_rl/agent_index/04_theory_and_offline_mbrl.md`, `references/dossiers/07_model_based_rl/dossier/04_theory_and_offline_mbrl.md`

### C9 — The VAML theorem bounds the loss, not the policy

**Was:** “proves a finite-sample bound on the resulting policy's suboptimality in terms of value-aware (rather than KL-divergence) model error”; “provides a finite-sample bound on policy suboptimality in terms of value-aware (rather than KL) model error.”

**Now:** “proves a finite-sample bound on the value-aware loss itself, not on the policy. For a policy bound the authors point to Ávila Pires and Szepesvári (2016). For the iterative variant, Theorem 2 of IterVAML (2018) bounds the loss of the learned policy by the model errors”

**Evidence:** Farahmand, Barreto and Nikovski (2017), Theorem 2; the authors write “we do not analyze the effect of the model estimation error on the quality of the policy” and refer for such a bound to Ávila Pires and Szepesvári (2016). Farahmand (2018), Theorems 2 and 3, for the iterative variant. Caught by reading both papers.

**Files:** `references/dossiers/09_decision_aware/agent_index/02_value_aware_loss_functions.md`, `references/dossiers/09_decision_aware/dossier/02_value_aware_loss_functions.md`

### C10 — CQL bounds the state value from below, not every Q-value

**Was:** “CQL: lower-bounds Q-values on out-of-distribution actions; prevents overestimation without data”

**Now:** “CQL: with a large enough penalty weight, the learned state value is a lower bound on the policy's value (Theorem 3.2); Q itself is a lower bound at each action only in the variant that does not raise the Q-values of the actions in the data (Theorem 3.1)”

**Evidence:** Kumar et al. (2020), arXiv:2006.04779. Before Theorem 3.2 the paper says that the Q-value of the version in use “may not be a point-wise lower-bound”. In a one-state example (reward 0, γ = 0, α = 1, learned policy (0.9, 0.1), data policy (0.5, 0.5)) the learned Q-value of the second action is +0.8, while the true value is 0 (computed). Caught by reading Theorems 3.1 and 3.2 and computing the example.

**Files:** `references/paper_index.md`

### C11 — MPC guarantees its constraints during learning only under conditions

**Was:** “The MPC structure itself provides sufficient inductive bias — constraint satisfaction, stability guarantees, physical structure — even during learning.”; “Follow-up work established safety guarantees” (essay). “MPC-based policy class guarantees constraint satisfaction during RL exploration | 2021” (index). “Provides the first integration with formal stability and safety guarantees: the closed-loop system stays within a robust positively invariant set throughout learning, while the policy converges to optimality under the RL-tuned parameters.”; “provides robust positive invariance throughout RL training.” (dossier 08).

**Now:** “The MPC structure lets constraints be stated and tightened. It does not guarantee them during learning” (essay). “MPC-based policy class guarantees constraint satisfaction during RL exploration if the uncertainty set contains every real transition” (index). “Convergence of the RL scheme is assumed, not proved, and "optimal" in the theorem refers to compressing the data into the uncertainty set, not to the policy.” (dossier 08).

**Evidence:** Gros and Zanon, arXiv:1904.04152, relax the constraints with slack variables and report that early in learning “The state trajectories often violate the state bound”. Zanon and Gros, arXiv:1906.04005v2, equation (11) and Fundamental Limitation 1, need an uncertainty set that contains every real transition. Their Theorem 2 begins “Consider a convergent RL scheme”. Caught by reading the conditions of the theorems.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/04_safe_rl_via_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/README.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/04_safe_rl_via_mpc.md`

### C12 — Tabular policy gradients do have global convergence guarantees

**Was:** “(TD3's clipped double-Q). No global convergence guarantee” (evidence matrix). “PG assumes function approximation.”; “Policy gradient assumes function approximation; tabular is a different regime.” (dossier 03).

**Now:** “natural policy gradient converges globally at a rate $O(1/T)$ that does not depend on the” number of states, when the advantages are exact; function approximation adds error terms, and no global guarantee “covers the deep methods as they are run.” (evidence matrix). “tabular policy-gradient theory exists and is out of scope.” (dossier 03).

**Evidence:** Agarwal, Kakade, Lee and Mahajan (2021), JMLR 22(98), arXiv:1908.00261, Lemma 5.1 and Theorem 5.3. Caught by checking the sentence against the policy-gradient theory of the last years.

**Files:** `references/evidence_matrix.md`, `references/dossiers/03_policy_gradient_ac/agent_index/README.md`, `references/dossiers/03_policy_gradient_ac/research_plan.md`

### C13 — Certainty-equivalent control: the cost gap is quadratic in the model error, and the cited paper gives no matching bound

**Was:** “characterized: certainty-equivalent control is $O(\varepsilon^{-2})$-efficient”; “(`mania2019certainty`) with matching identification bounds (`dean2020sample`), and policy”

**Now:** “characterized: certainty-equivalent control has a cost gap quadratic in the model error,” hence of order 1/N in the number of samples, against 1/√N for the robust design of Dean et al., “which tolerates larger model errors;”

**Evidence:** Mania, Tu and Recht (2019), arXiv:1902.07826v2, abstract and Theorem 2. Dean et al., arXiv:1710.01688v3: “While we produce reasonable worst-case upper bounds for this problem, we know of no lower bounds.” Caught by reading both papers.

**Files:** `references/evidence_matrix.md`

### C14 — Kordabad et al. (2024) extend an existence result; there are no special structural conditions

**Was:** “Proves MPC policy is equivalent to an MDP policy under specific structural conditions” (index). “Formal MDP-OCP equivalence under regularity assumptions; closes the theoretical loop opened by Gros & Zanon 2020”; “Formal MDP-OCP equivalence under regularity, even when the OCP uses an inexact deterministic model”; “formal MPC-MDP equivalence under regularity” (dossier 08).

**Now:** “existence only, since the costs are built from V* and Q*” (index). “existence result, which already covers a wrong model, to an undiscounted finite-horizon problem.” (dossier 08). “extend this existence result to a finite-horizon problem without a discount factor, again with costs built from Q* and V*.” (essay).

**Evidence:** arXiv:2210.04302v2, Assumption 1 (V* stays finite in expectation) and Theorem 1. The theorem of C1 already covered a wrong model; new is the problem without a discount. Theorem 2, for the infinite horizon, needs a restriction on the admissible policies that the printed version lacks. Counterexample: the true system s⁺ = 2s + a with cost s² + a² and no discount, and the model ŝ⁺ = ŝ + a; the feedback a = −4s has the modified stage cost −4.18 s² and the model loop factor −3, so its cost tends to −∞. Caught by comparing the theorem with that of the 2020 paper.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/01_rl_tuned_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/01_rl_tuned_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/research_plan.md`

### C15 — Optimal dual control and Bayesian RL solve the same problem; Feldbaum gave no decomposition

**Was:** “Feldbaum's exploration-exploitation decomposition is mathematically equivalent to Bayesian RL”; “is the most direct classical predecessor of RL's exploration-exploitation tradeoff” (essay). “Originates the dual-control problem and the probing-vs-caution tradeoff” (dossier 10).

**Now:** “optimal dual control and Bayes-adaptive RL solve the same dynamic program, whose state is the physical state together with the posterior over models”; “is where the exploration-exploitation tradeoff was first posed in general”

**Evidence:** Bertsekas, *Lessons from AlphaZero* (2022), section 6.7, equation (6.48): the state of the program is the physical state together with the belief over the model; its value equals that of the program over the whole history, which is equation (2.101) in *A Course in Reinforcement Learning* (2nd edition, 2025). Ghavamzadeh et al., arXiv:1609.04436, section 4.1, for Bayesian RL. Meijer and Rantzer, arXiv:2608.20073, give Feldbaum the priority for the general problem and date the narrower bandit problem to Thompson (1933). Caught by writing down both dynamic programs.

**Files:** `notes/rl_mpc_synthesis.md`, `references/dossiers/10_adaptive_control/agent_index/05_dual_control_and_bridges.md`, `references/dossiers/10_adaptive_control/dossier/05_dual_control_and_bridges.md`, `references/dossiers/10_adaptive_control/research_plan.md`

### C16 — Linear dynamics with a nonlinear readout do not limit what an SSM can estimate

**Was:** “This reveals a fundamental limitation: the core dynamics remain linear, with nonlinearity only in observation mappings.” (essay). “SSMs equivalent to Wiener models in systems identification; control-theoretic interpretation” (index).

**Now:** “this is not a limit on what the model can estimate: a stable linear recurrence that is driven by the measured output, is fast enough and of high enough dimension, and has a suitable nonlinear readout is a nonlinear Luenberger observer” (essay, for a deterministic plant whose state the output determines). The limit appears when the latent state must evolve linearly in imagination. “A stack of SSM layers is a series of Wiener systems; Schur-stable layers make the stack incrementally input-to-state stable (Prop. 2)” (index).

**Evidence:** Andrieu et al. (2026), arXiv:2611.09217, Theorems 3.4 to 4.1; Kvalheim and Arathoon, arXiv:2305.18288, Corollary 6; Liu, Ozay and Sontag, arXiv:2312.17045, Corollary 3; Bonassi et al., arXiv:2312.06211, Proposition 2. Caught by a search for theorems on what such models can represent.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C17 — Grüne (2013) proves near-optimal average performance, not stability

**Was:** “showed economic MPC can be stable without terminal constraints under dissipativity” (essay). “Proves asymptotic performance without terminal cost/constraints under dissipativity” (index).

**Now:** “has near-optimal average performance and converges to a neighborhood of the optimal steady state, under strict dissipativity and controllability conditions” (essay). “Near-optimal average performance and convergence to a neighbourhood of the optimal steady state, under strict dissipativity and controllability” (index).

**Evidence:** Grüne (2013), doi:10.1016/j.automatica.2012.12.003, abstract and Theorem 4.2; the conclusions list the construction of a Lyapunov function as future work. Caught by reading Theorem 4.2.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C18 — Section 2.3 of the 2024 paper treats a one-dimensional problem and gives no proof

**Was:** “is proven rigorously for the Riccati equation in LQR (Section 2.3 of the paper)” (essay). “proves superlinear convergence for LQR (Riccati equation);”; “Superlinear convergence proven for LQR.” (dossier 08). “Formal unification of MPC and RL through abstract DP; rollout as common thread” (index).

**Now:** “for the Riccati equation of the *one-dimensional* linear quadratic problem, without proving it there” (essay). “proves superlinear convergence for the one-dimensional linear-quadratic problem (Section 4.4) and a local quadratic rate for finitely many states and controls (Appendix A);” (dossier 08, on the book). “Conceptual framework linking RL and MPC through Newton's method: off-line training plus on-line play” (index).

**Evidence:** Bertsekas (2024), arXiv:2406.00592, section 2.3: “These facts admit a simple proof for the linear-quadratic case”; the abstract announces “a new conceptual framework”. *Lessons from AlphaZero*, section 4.4, equation (4.8), proves the scalar case. Matrices: Hewer (1971) and Li et al. (2023), doi:10.1016/j.ifacol.2023.10.1133. Caught by looking up the section that the essay cites.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/05_theory_bridges.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/README.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/05_theory_bridges.md`

### C19 — The first lookahead step needs precision, not exactness

**Was:** “The paper also demands that the **first lookahead step be solved exactly** — any approximation destroys the Newton-step character.”

**Now:** “The paper also says that the **first lookahead step** "needs to be implemented with precision."” With discount factor α, “an ε-suboptimal minimization adds at most ε/(1−α) to the loss bound”.

**Evidence:** Bertsekas (2024), section 2.8 (section 2.9 in arXiv v3). The bound follows from the contraction property; it held on 300 random finite problems (computed). Caught by reading the sentence in the paper.

**Files:** `notes/rl_mpc_synthesis.md`

### C20 — Economic MPC is no worse on average than a periodic orbit, not strictly better

**Was:** “controllers that asymptotically guarantee strictly better performance than the optimal periodic control.”; “variants that guarantee improvement over optimal periodic control.”

**Now:** “one whose average cost is guaranteed to be no worse than that of a chosen periodic orbit, and one that enforces constraints on average quantities.”

**Evidence:** Angeli, Amrit and Rawlings (2012), doi:10.1109/TAC.2011.2179349, Theorem 4, states ≤, and only for the variant with a periodic terminal constraint. The abstract speaks of improved performance, the theorem does not. Caught by reading the theorem behind the abstract.

**Files:** `references/dossiers/05_nonlinear_mpc/agent_index/04_stability_and_pedagogy.md`, `references/dossiers/05_nonlinear_mpc/dossier/04_stability_and_pedagogy.md`

### C21 — Minimizing the Bellman residual is not what RL-tuned MPC does, and it guarantees no good policy

**Was:** “RL-tuned MPC minimizes this over MPC parameters.”

**Now:** “RL-tuned MPC uses it as a learning signal; a small residual does not guarantee a good policy.”

**Evidence:** arXiv:1904.04152 uses Q-learning and policy-gradient steps. arXiv:1906.04005, p. 10: Q-learning “will in general not deliver the best performance that can be attained with the selected parametrization”. Caught by reading what the two papers minimize.

**Files:** `references/dossiers/08_mpc_rl_hybrids/agent_index/README.md`

### C22 — Kakade (2001) proves where the natural gradient points, not that it is faster

**Was:** “natural gradient converges faster than vanilla”

**Now:** “the natural gradient moves toward the greedy, policy-iteration action; faster than the plain gradient in the paper's experiments”

**Evidence:** Kakade (2001), Theorems 2 and 3. The higher speed is an experimental result of the paper. Caught by reading the theorems.

**Files:** `references/paper_index.md`

### C23 — The Rohrs instability has two mechanisms, and one needs no special frequency

**Was:** “sinusoidal reference inputs, canonical MRAC adaptation drives parameter estimates to instability.”; “canonical MRAC adaptation drives parameters to instability under bounded sinusoidal reference inputs.”; “Explicit MRAC failure under unmodeled dynamics + sinusoidal reference;”

**Now:** “inputs at specific frequencies, or output disturbances at any frequency including a constant one, can drive the parameter estimates of canonical MRAC without bound.”

**Evidence:** Rohrs et al. (1985), doi:10.1109/TAC.1985.1104070, abstract: “sinusoidal output disturbances at any frequency (including dc), can cause the loop gain to increase without bound”. Caught by reading the abstract to its end.

**Files:** `references/dossiers/10_adaptive_control/agent_index/03_robustness_modifications.md`, `references/dossiers/10_adaptive_control/agent_index/README.md`, `references/dossiers/10_adaptive_control/dossier/03_robustness_modifications.md`

### C24 — The comparisons found do not show that model-free RL has definitively won against MPC

**Was:** “## 2. Where model-free RL has definitively won”; “represent **solved problems** by RL standards where MPC remains impractical”; “cannot be closed by faster solvers alone”; “RL has achieved superhuman performance in domains where MPC is computationally intractable”; “model-free RL succeeded at what MPC could not practically achieve”; “## 5. Policy gradients win in three specific regimes”; “three regimes where policy gradient methods hold clear advantages”

**Now:** “## 2. Where model-free RL has its strongest results”; “They do not show that MPC could not do these tasks”; “RL's own results are not complete solutions either: the Rubik's cube policy completed 2 of 10 full scrambles, and the champion-level drone won 15 of 25 races.”; “## 5. Three regimes often named as favorable to learned policies”

**Evidence:** Song et al. (2023), *Science Robotics* 8(82), arXiv:2310.10943: on one racing quadrotor RL won because it optimized a better objective, and MPC optimized a shared objective better. Krinner et al. (2024), arXiv:2403.17551, Table I: MPC with gate constraints, a learned residual model and automatic tuning matched the lap time of RL and completed all ten flights. MPC has controlled the plasma shape of the tokamak of Degrave et al. (Mele et al., IEEE CCTA 2025). Caught by collecting the studies that compare both methods on one system.

**Files:** `notes/rl_mpc_synthesis.md`

### C25 — The humanoid comparison was made in simulation, against a controller not identified as MPC

**Was:** “The RL policy **outperformed Agility's production MPC controller** across flat ground, steps, and unstable planks in simulation”; “The Radosavovic et al. (2024) result is the cleanest head-to-head comparison: RL outperforms a production MPC controller on the same hardware for the same humanoid robot.”

**Now:** “the RL policy **outperformed the robot's native controller** on steps and unstable planks, while both walked well on slopes”; “The paper calls that controller model-based and does not identify it as MPC.”

**Evidence:** Radosavovic et al. (2024), *Science Robotics* 9(89): “we used the high-fidelity simulator by Agility Robotics”, with 10 runs per terrain; “We did not evaluate the controllers on this terrain in the real world” (planks). Only the failure on steps was reproduced on the robot. Caught by a contradiction inside the essay: one passage said simulation, the other hardware.

**Files:** `notes/rl_mpc_synthesis.md`

### C26 — No state dimension separates practical from impractical MPC

**Was:** “practical dimensionality thresholds are stark:”; “- **n_x ≤ 12**: Real-time NMPC at kHz rates (quadrotors, vehicles). Solve times: sub-ms.”; “- **n_x = 12–30**: Real-time at 100–500 Hz with specialized solvers”; “- **n_x = 30–100**: Frontier territory.”; “- **n_x > 100**: Generally impractical for online MPC.”; “dimensions where pure online MPC is impractical”

**Now:** “For fast robots there is thus still a practical limit, but it is not a fixed state dimension.” A table of measured cases replaces the four bands.

**Evidence:** The bands are not in the survey that was cited for them (Katayama, Murooka and Tazaki 2023), which lists whole-body MPC at 80 to 175 Hz in 2018. Measured on hardware: 36 states at about 500 Hz and 38 states at about 333 Hz (Bishop et al. 2025), 61 states at 50 Hz (Fang and Chou, arXiv:2604.07644). Qin and Badgwell (2003) report an industrial controller with 603 outputs and 283 inputs. Caught by looking for the bands in the cited source.

**Files:** `notes/rl_mpc_synthesis.md`

### C27 — The speed advantage of a policy network had no source and is not super-linear in general

**Was:** “runs in **~0.1–1 ms on CPU**, including on edge hardware like Raspberry Pi 4. This gap is not a constant factor — it widens super-linearly with dimensionality.”; “The deployment-time advantage is unambiguous for high-dimensional systems”; “RL inference at ~1 ms versus MPC solving at ~10–100 ms for high-dimensional systems”; “## 4. The computational arithmetic strongly favors RL at deployment”

**Now:** “Published inference times still range widely, from a 50 µs budget for the tokamak policy (Degrave et al., 2022) to 8 ms for Swift's 2 × 128 network on an embedded processor (Kaufmann et al., 2023).”; “The useful distinction is therefore between **amortized** control, which does its computation before deployment, and **online** optimization, which computes at every step”; “## 4. Computation at deployment: amortized against online optimization”

**Evidence:** No source was found for the old figure. Operation counts, recomputed: one iteration of an MPC solve with a stored factorization (36 states, 12 inputs, horizon 20) takes 66,240 multiply-accumulates; a policy with two layers of 256 units, 48 inputs and 12 outputs takes 80,896. A constrained solve needs several iterations (twenty in Bishop et al. 2025), so the count is usually still on the side of the policy. Caught by looking for a source and counting operations.

**Files:** `notes/rl_mpc_synthesis.md`

### C28 — The cost of training RL ranges from minutes to months

**Was:** “though RL's massive offline training cost (days to weeks on GPU clusters) must be amortized.”

**Now:** “RL's training cost has to be amortized too, and it ranges from about ten minutes for a racing policy (Song et al., 2023) to 180 days of training, spread over ten months, for OpenAI Five (Berner et al., 2019).”

**Evidence:** Song et al. (2023), arXiv:2310.10943, and Berner et al. (2019), arXiv:1912.06680. Caught by comparing the range with the papers that the essay cites.

**Files:** `notes/rl_mpc_synthesis.md`

### C29 — O(N(n_x + n_u)³) is the cost of the structure-exploiting solver, not of the dense one

**Was:** “The computational cost scales as approximately **O(N(n_x + n_u)³)** per SQP iteration for dense systems”

**Now:** “costs approximately **O(N(n_x + n_u)³)** per interior-point iteration”; “If the states are eliminated first (condensing), each iteration factorizes a dense matrix in the N n_u inputs instead, at a cost of O((N n_u)³)”

**Evidence:** Frison and Diehl (2020), arXiv:2003.02547 (HPIPM). The linear MPC worksheet of `references/evidence_matrix.md` already had it right. Caught by comparing the essay with the evidence matrix.

**Files:** `notes/rl_mpc_synthesis.md`

### C30 — In-hand manipulation is hard for gradient-based MPC, not for all MPC

**Was:** “The contact dynamics of in-hand manipulation are too complex and discontinuous for tractable MPC formulation.”

**Now:** “Contact makes in-hand manipulation hard for gradient-based MPC, but sampling-based MPC has since reoriented a cube on a real hand (DROP, Li et al., *ICRA* 2025: a median of 19.5 rotations, against 0 for the iterative linear-quadratic regulator, iLQR, which uses derivatives of the model).”

**Evidence:** DROP, arXiv:2409.14562: ten hardware trials, 120 rollouts per planning step. The same paragraph now also says that the Rubik's cube policy completed 2 of 10 full scrambles and followed face turns computed by a classical solver (arXiv:1910.07113). Caught by a search for MPC on real hands.

**Files:** `notes/rl_mpc_synthesis.md`

### C31 — Swift beat two league world champions, not three world champions, and not in every race

**Was:** “**Superhuman drone racing.**”; “which beat three human world champions in head-to-head races”; “recording the fastest lap time ever achieved on the course”; “make accurate modeling for MPC extremely difficult”

**Now:** “**Champion-level drone racing.**”; “which raced three human champions, two of them world champions of international leagues”; “It won 15 of 25 races and recorded the fastest race time on the course.”; “contouring MPC matched RL's lap time on a laboratory track (5.38 ± 0.26 s against 5.35 ± 0.15 s)”

**Evidence:** Kaufmann et al. (2023), *Nature* 620:982–987, abstract and race table (5 of 9, 4 of 7 and 6 of 9 races won). Krinner et al. (2024), arXiv:2403.17551, Table I. Caught by reading the race table of the paper.

**Files:** `notes/rl_mpc_synthesis.md`

### C32 — The survey does not say that RL excels where the dynamics are too complex to model

**Was:** “The common thread across all successes: RL excels when dynamics are too complex to model accurately, the task demands adaptation to unseen conditions, and massive parallel simulation is available.”

**Now:** “The survey finds the most mature results where the dynamics are "relatively stable and easy to simulate," and for whole-body control of mobile manipulators it reports that RL "has been explored as a powerful alternative" where the dynamics are "hard to model" or where inference-time computation is constrained.” “This essay's own reading of the common thread is that the task is hard to optimize online yet possible to simulate in bulk, and that it demands adaptation to unseen conditions.”; “HIL-SERL, trained on the real robot, is the exception.”

**Evidence:** Tang et al. (2025), arXiv:2408.03539, section 4.4 for the quotation on mobile manipulators. Caught by looking for the three conditions in the cited survey, which does not state them together.

**Files:** `notes/rl_mpc_synthesis.md`

### C33 — There is no consensus that models should be learned for decisions

**Was:** “The field is moving toward a consensus that **models should be learned for decision-making, not for prediction accuracy**.”; “## 6. Decision-aware model learning is converging on a paradigm shift”; “is converging on the right principle — learn models for decisions, not predictions” (essay). “Unifies decision-aware model learning approaches under single theoretical framework” (index).

**Now:** “## 6. Decision-aware model learning: a sound principle with mixed evidence”; “It has not displaced likelihood training”; “names the right target for value-based planning” but “its measured benefit is uneven” (essay). “Survey of 46 papers in four categories; reports no consensus on what to model” (index).

**Evidence:** Wei et al. (2024), arXiv:2310.06253v2: “no consensus on the aspects of the environment to model and how the model should be learned”. Jiang et al. (ICML 2026): “maximum likelihood remains the dominant paradigm”. The idea is not new: Gevers (2005), section 1, dates identification for control to about 1990. Caught by reading the survey that was cited for the consensus.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C34 — Model likelihood and return are weakly correlated, not uncorrelated or anticorrelated

**Was:** “does not correlate with — and can anticorrelate with — improvement in downstream control return.”; “is uncorrelated (sometimes anti-correlated) with downstream control performance.” (dossier 09). “Maximum likelihood model training misaligned with control performance; proposes alternatives” (index).

**Now:** “correlates only weakly and inconsistently with return (correlations of likelihood and reward from −0.06 to 0.59).” (dossier 09). “proposes a first re-weighting remedy” (index).

**Evidence:** Lambert et al. (2020), arXiv:2002.04523: the correlations are 0.59, 0.34 and −0.06 on cartpole and 0.07, 0.46 and 0.19 on half-cheetah. One model with slightly higher likelihood (4.85 against 4.83) gets reward 98 instead of 176, but it was constructed for that purpose. The paper offers “an initial method to mitigate the mismatch issue by re-weighting”. Caught by reading the figures of the paper.

**Files:** `references/paper_index.md`, `references/dossiers/09_decision_aware/agent_index/05_objective_mismatch_analysis.md`, `references/dossiers/09_decision_aware/agent_index/README.md`, `references/dossiers/09_decision_aware/dossier/05_objective_mismatch_analysis.md`

### C35 — Value equivalence is relative to sets of policies and functions, and it does not settle why MuZero works

**Was:** “formalized why MuZero succeeds: two models are value-equivalent if they yield identical Bellman updates” (essay). “Model need only be value-equivalent, not observation-equivalent; formalizes decision-aware models” (index). “explains why MuZero's model can be radically simpler than the true environment without losing planning quality.” (dossier 09).

**Now:** “calls two models value-equivalent, with respect to a set of policies and a set of functions, if they yield identical Bellman updates on those sets”; “The authors offer this as an explanation of MuZero's success” (essay). “A model need only give the same Bellman updates with respect to a set of policies and a set of functions; it need not predict observations” (index). “the authors offer it as an explanation of why MuZero can plan with a model that ignores much of the true environment.” (dossier 09).

**Evidence:** Grimm et al. (2020), arXiv:2011.03506, definition of value equivalence. Against the explanation: He et al., arXiv:2306.00840v4, find that the learned model is “generally not accurate enough for policy evaluation”, over long horizons not even for the policy that collected the data, and that it gets worse as the evaluated policy moves away from that one. Caught by reading the definition.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`, `references/dossiers/09_decision_aware/research_plan.md`

### C36 — MuZero was superhuman on average, not on all 57 Atari games

**Was:** “demonstrated superhuman performance across 57 Atari games plus Go, Chess, and Shogi”

**Now:** “reached superhuman mean and median scores on 57 Atari games, with six games below human level, and superhuman play in Go, Chess, and Shogi”

**Evidence:** Schrittwieser et al. (2020), arXiv:1911.08265, Table S1: Montezuma's Revenge, Pitfall, Private Eye, Skiing, Solaris and Venture are below human level. Caught by reading the table of all games.

**Files:** `notes/rl_mpc_synthesis.md`

### C37 — OpenAI Five: 20,000 is the number of decisions, not of observed values

**Was:** “80,000 ticks per game, 5 agents, partial observability, ~20,000 dimensional observations — that is fundamentally incompatible with any MPC formulation.”; “each individually sufficient to make MPC infeasible”; “80,000 tick horizons”

**Now:** “about 20,000 decisions per game, 5 agents, partial observability, about 16,000 observed values per decision — that no MPC formulation has approached.”; “it is probably the combination that has kept online optimization out; this is an inference of the essay, which no study cited here tests.”; “about 20,000 decisions per game in Dota 2 (OpenAI Five)”

**Evidence:** Berner et al. (2019), arXiv:1912.06680: about 16,000 observed values, and about 20,000 steps in an episode of about 80,000 game ticks. For the second quotation there was no source: large industrial MPC (C26) and MPC under partial observation exist. Caught by reading the numbers in the paper.

**Files:** `notes/rl_mpc_synthesis.md`

### C38 — Ernst et al. (2009) found RL and MPC essentially equivalent

**Was:** “finding MPC had convergence problems while RL provided more robust solutions”

**Now:** “found the resulting policies essentially equivalent: MPC was slightly less robust numerically and slightly more accurate.”

**Evidence:** Ernst et al. (2009), *IEEE Trans. SMC-B* 39(2):517–529, on power oscillation damping with the same model for both methods: “essentially policies equivalent”. Caught by reading the paper.

**Files:** `notes/rl_mpc_synthesis.md`

### C39 — DDPG beats MPC in cruise control only under large modeling errors

**Was:** “Cai et al. (arXiv:1910.12047, 2019) showed DDPG outperforms MPC” (essay). “Head-to-head comparison; MPC better with accurate model, DDPG better under model mismatch” (index).

**Now:** “found DDPG better than MPC for adaptive cruise control only under large modeling errors, and worse outside its training range” (essay). “With an exact model and test inputs inside the training range, DDPG matches MPC with a long enough horizon (episode cost 5.8 % above the optimum); outside that range it degrades; under large modelling errors it does better than this MPC, which is not a robust one” (index).

**Evidence:** The authors are Lin, McPhee and Azad (arXiv record; *IEEE Transactions on Intelligent Vehicles* 6(2):221–231, 2021). Abstract: “the DRL solution is equivalent to MPC with a sufficiently long prediction horizon”, and the performance “degrades when the testing inputs are outside the training data range”. Caught by reading the abstract and comparing the authors.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C40 — MPC does not require smooth, differentiable costs

**Was:** “MPC's requirement for smooth, differentiable cost functions cannot match”

**Now:** “gives it a flexibility that gradient-based MPC lacks; sampling-based MPC does not need smooth costs either.”

**Evidence:** Path-integral MPC (Williams et al., arXiv:1707.02342) and planning by the cross-entropy method use cost values only, no derivatives; C30 has a hardware example with contact. Caught by comparing the sentence with the update rule of these planners.

**Files:** `notes/rl_mpc_synthesis.md`

### C41 — The MPC² paper shows MPC succeeding at 700 actuators, with a few dozen rollouts

**Was:** “They acknowledge that MPC success has been "limited to low-dimensional systems."” (essay). “GPU-parallelized MPC with thousands of parallel solves; enables population-based MPC” (index).

**Now:** “the pair controls the whole-body model **without training**, where the paper's RL baseline needs at least a day. It runs at about a fifth of real-time speed.” (essay). “sampling-based planning of target postures over a proportional controller, for a high-dimensional human body model” (index).

**Evidence:** Wei et al. (ICLR 2025), arXiv:2505.08238. The exact words are “limiting the success of MPC primarily to low-dimensional systems”, about earlier work. The planner uses 64 rollouts, and “at most a few dozen” run in parallel. Caught by reading the paper; its title was also wrong in the index (C132).

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C42 — acados solves its benchmark in about a millisecond, and its solvers are not generated from templates

**Was:** “achieves sub-millisecond solve times for small systems (n_x ≤ 6)” (essay). “Template-based code generation for real-time NMPC; microsecond solve times” (index).

**Now:** “On a simulated chain of masses its median time per control step was 1.05 ms.” (essay). “Modular C solvers for real-time NMPC; about 1 ms per iteration on the paper's benchmark” (index).

**Evidence:** Verschueren et al. (2022), arXiv:1910.13753, Table 5 (21 states, 3 inputs, horizon 40; acados makes one real-time iteration per step; IPOPT, called through CasADi and run to convergence, takes 59.84 ms). The abstract says “without the need to rely on automatic code generation”. Caught by reading the abstract and Table 5.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C43 — acados does not contain IPOPT

**Was:** “IPOPT is the canonical large-scale NLP solver embedded inside virtually all modern NMPC pipelines (CasADi, acados via HPIPM fallback, do-mpc, OpenOCL, the Rawlings-Mayne-Diehl textbook examples).”; “NMPC pipelines (CasADi, acados, do-mpc, OpenOCL).”; “- **"What solver is inside acados / do-mpc / CasADi?"**”

**Now:** “acados does not embed it: acados uses SQP or the real-time iteration with a QP solver such as HPIPM.”

**Evidence:** Verschueren et al., arXiv:1910.13753: IPOPT appears only as an external baseline in Table 5. Caught by a contradiction inside the dossier, which names HPIPM correctly two lines below the third quotation.

**Files:** `references/dossiers/05_nonlinear_mpc/agent_index/01_formulation_and_solvers.md`, `references/dossiers/05_nonlinear_mpc/agent_index/README.md`, `references/dossiers/05_nonlinear_mpc/dossier/01_formulation_and_solvers.md`

### C44 — The FORCES NLP paper does not describe the solver as made for automotive hardware

**Was:** “The commercial counterpart to acados. Optimized for short-horizon dense NMPC on automotive-grade hardware; widely used in industrial NMPC deployments (vehicle dynamics, drone trajectory control).”; “The commercial counterpart to acados: a stand-alone code-generation pipeline (embotech FORCES PRO) optimized for short-horizon dense NMPC on automotive-grade hardware.”

**Now:** “Exploits the multistage sparsity of OCPs in an interior-point method and generates stand-alone code for embedded targets.”

**Evidence:** Zanelli et al. (2020), doi:10.1080/00207179.2017.1316017: the method exploits sparsity, the opposite of a dense formulation, and the examples are a robotic manipulator, a quadcopter and vehicle path planning. Caught by reading the paper.

**Files:** `references/dossiers/05_nonlinear_mpc/agent_index/02_real_time_and_embedded.md`, `references/dossiers/05_nonlinear_mpc/dossier/02_real_time_and_embedded.md`

### C45 — VAML and IterVAML do not weight errors by the size of the value

**Was:** “Weight model loss by value relevance; model errors in high-value regions matter most”; “IterVAML: iteratively reweights model loss using current value function estimates” (index). “fit the model with a loss weighted by V_{k-1}”; “fit the model using a value-weighted loss based on the previous iteration's value estimate”; “weights model fitting by the previous-iteration value function” (dossier 09).

**Now:** “Fits the model P̂ so that (P̂ − P)V is small for every V in a chosen class; matters when the model class is too small”; “IterVAML: replaces the worst case over a class of value functions by the current value iterate, and bounds how the errors propagate” (index). “fits the model so that its expected next value under the previous value function matches the data” (dossier 09).

**Evidence:** Farahmand, Barreto and Nikovski (2017): the loss is the largest value of |(P̂ − P)V|² over a class of functions V, averaged over the data. The error counts wherever it changes the expected value, not where the value is large. Farahmand (2018) for the iterative variant. Caught by reading the definition of the loss.

**Files:** `references/paper_index.md`, `references/dossiers/09_decision_aware/agent_index/02_value_aware_loss_functions.md`, `references/dossiers/09_decision_aware/agent_index/README.md`, `references/dossiers/09_decision_aware/dossier/02_value_aware_loss_functions.md`

### C46 — VaGraM weights each state dimension separately, and its published gains were corrected

**Was:** “VaGraM: weights model gradients by value gradient magnitude; improves policy-relevant accuracy” (index). “Rescales the model-prediction MSE loss by the local gradient norm of the current value function”; “performance remains stable as model capacity shrinks where MLE rapidly degrades.”; “performance stays stable as model capacity shrinks and in the presence of distracting state dimensions where MLE rapidly degrades.”; “reweights MSE loss by the local gradient norm of the current value function.” (dossier 09). “made this practical by re-weighting model errors with value function gradients, demonstrating robustness under limited model capacity and distracting state dimensions.” (essay).

**Now:** “weights each state dimension's squared error by the squared value gradient in that dimension; helps with small networks and with extra state dimensions that play no role in the task” (index). “with gains for small networks and distracting inputs, and parity or worse elsewhere in the authors' corrected runs” (essay).

**Evidence:** Voelcker et al. (2022), arXiv:2204.01464v2: the loss is Σ (f − s′)ᵀ diag(∇V(s′))² (f − s′). A common factor for all dimensions would not change which model error within one sample matters. Appendix D.2 says that earlier experiments “were faulty due to a bug in the experimental code discovered after publication”. Caught by reading the loss and Appendix D.2.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`, `references/dossiers/09_decision_aware/agent_index/02_value_aware_loss_functions.md`, `references/dossiers/09_decision_aware/agent_index/README.md`, `references/dossiers/09_decision_aware/dossier/02_value_aware_loss_functions.md`

### C47 — Sample-based value-aware losses are uncalibrated for stochastic models

**Was:** “shows IterVAML and MuZero losses are members of a single parametric family.” (essay). “Calibrates value-aware loss with bias-variance control; more stable than prior VAML methods” (index).

**Now:** “these losses are uncalibrated when the model is stochastic, that is, minimizing them need not recover the correct model and value function; a variance correction repairs model learning, but MuZero-type value learning with a stochastic model remains biased.” (essay). “Shows that sample-based value-aware losses, MuZero's included, are uncalibrated for stochastic models” (index).

**Evidence:** Voelcker et al. (2025), arXiv:2505.22772v2, calls them “uncalibrated surrogate losses”; the correction subtracts the variance over at least two model samples. The paper attributes stability to the architecture, not to the loss. The old essay sentence left out the main result. Caught by reading the paper.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C48 — VAML means Value-Aware Model Learning, and it was not the first model selection by value

**Was:** “Farahmand's Value-Aware Model Loss (”; “provided the first formal losses that align model learning with downstream value estimation”

**Now:** “Value-Aware Model Learning by Farahmand, Barreto and Nikovski (”; “are early formal losses in the RL literature that align model learning with value estimation; Joseph et al. (*ICRA 2013*) had already selected models by expected return.”

**Evidence:** Farahmand, Barreto and Nikovski (2017) write “Value-Aware Model Learning (VAML)”. In control, Gevers (2005), section 1, dates identification for control to about 1990. Caught by reading the title page.

**Files:** `notes/rl_mpc_synthesis.md`

### C49 — TD-MPC is only partly decision-aware, and TD-MPC2 is no longer the frontier

**Was:** “operationalizes decision-aware learning in continuous control: a Task-Oriented Latent Dynamics model jointly trains dynamics, rewards, values, and policy via temporal difference learning”; “represents the current frontier”

**Now:** “partly operationalizes decision-aware learning in continuous control: a Task-Oriented Latent Dynamics model is trained jointly on rewards, values and a latent self-prediction term, which is not decision-aware”; “represented the frontier in 2024.”

**Evidence:** Hansen et al. (2022), arXiv:2203.04955, for the loss. Newer work: Newt (ICLR 2026), arXiv:2511.19584, and MBDPO, arXiv:2605.26282, train one agent on 200 tasks; two model-free agents beat TD-MPC2 on Gym and on the DeepMind Control Suite in the tables of arXiv:2601.21306. Caught by reading the loss, and a search for newer work.

**Files:** `notes/rl_mpc_synthesis.md`

### C50 — The dog of TD-MPC2 has 38 action dimensions

**Was:** “including 21-DoF humanoid and 36-DoF dog locomotion”

**Now:** “including a humanoid with 21 actions and a dog with 38 (as TD-MPC2 reports them)”

**Evidence:** Hansen et al. (2024), arXiv:2310.16828, give the action space as R³⁸. The number 36 is in a later paper on TD-MPC2. Actions were also called degrees of freedom, which they are not. Caught by comparing the numbers with the paper.

**Files:** `notes/rl_mpc_synthesis.md`

### C51 — HIL-SERL needed six hours for the timing belt

**Was:** “within just 1–2.5 hours of real-world training”

**Now:** “after 1 to 2.5 hours of real-world training on nearly all of them (6 hours for the timing belt). Its baselines were imitation learning and RL, not MPC.”

**Evidence:** Luo et al. (2025), Table 1a; the text says “on nearly all the tasks”. The essay names timing belt assembly as one of the tasks. Caught by reading Table 1a.

**Files:** `notes/rl_mpc_synthesis.md`

### C52 — The quotation about legged controllers is not about MPC

**Was:** “MPC state-machine controllers had "escalated in complexity”

**Now:** “Conventional state-machine controllers, in the words of the published abstract of Lee et al., "have increased in complexity but fallen short of the generality and robustness of animal locomotion."”; “counted as four robot-hours, that bounds the failure rate only below 0.75 per hour at 95% confidence”

**Evidence:** Lee et al. (2020), abstract: “conventional controllers for legged locomotion are based on elaborate state machines”; MPC is not named. The old words are those of the arXiv version, arXiv:2010.11251; the published abstract differs. The bound is −ln(0.05)/4 = 0.749 (computed). Caught by looking up the quotation.

**Files:** `notes/rl_mpc_synthesis.md`

### C53 — Offline RL replaces interaction by coverage; it does not remove the cost of data

**Was:** “**Offline RL erodes MPC's sample efficiency advantage.**”; “addressing the primary practical objection to RL (unsafe/expensive data collection)”

**Now:** “**Offline RL moves the cost from interaction to coverage.**”; “Offline RL's guarantees depend on the data.”; “With function approximation, good coverage is not enough”

**Evidence:** Jin et al., arXiv:2012.15085, Theorem 4.2; Foster et al., arXiv:2111.10919, Theorem 1.1. Caught by a search for theorems on offline learning.

**Files:** `notes/rl_mpc_synthesis.md`

### C54 — The robotics community has not decided for end-to-end RL

**Was:** “**The robotics community's practical verdict.** Sergey Levine's group at Berkeley has consistently demonstrated that end-to-end RL, not MPC, is the path to generalist robotic systems.”

**Now:** “**Robotics research uses both.** Sergey Levine's group at Berkeley is known for end-to-end learning”; “The same group has also published MPC with learned models”; the models of the Open X-Embodiment collaboration were trained by imitation, “so it is evidence for learning from large data sets, not for RL.”

**Evidence:** MPC with learned models from the same group: arXiv:1805.12114 and arXiv:1812.00568. Open X-Embodiment, arXiv:2310.08864: more than a million trajectories, about 580,000 of them grasp attempts of the RL system QT-Opt; its models are trained by imitation, and the words “reinforcement learning” occur only in its reference list (text search). Boston Dynamics describes the controller of its robot Spot as a hybrid of MPC and RL. Caught by a text search of the paper that was cited in support.

**Files:** `notes/rl_mpc_synthesis.md`

### C55 — Representation learning is one shared bottleneck; that it matters more than the planner was not shown

**Was:** “**Representation learning is the shared bottleneck.**”; “showed contrastive representation learning nearly closed the gap between pixel-based and state-based RL.”; “achieved this with simple random crop augmentation”; “this shared bottleneck is more fundamental than the choice of planning algorithm”; “The field's genuine blind spot is representation learning”

**Now:** “**Representation learning is a shared bottleneck.**”; “nearly matched the sample efficiency of state-based methods on the DeepMind Control Suite.”; “improved pixel-based control with random-shift augmentation”; “what that state must keep depends on the task and on the planner: with one and the same encoder, a latent linear-quadratic controller failed in every CartPole trial while sampling and gradient planners succeeded in 90–100%”

**Evidence:** Toso et al. (2026), arXiv:2610.07540, Table 1, for the encoder and the planners. Yarats et al., arXiv:2107.09645 (DrQ-v2), use random shifts and compare with other pixel-based methods, not with state-based RL. In the main experiments of CURL and DrQ-v2 the critic also trains the encoder. CURL's Appendix E.3 (Figure 9, arXiv:2004.04136v4) isolates the representation by training the convolutional layers with the contrastive loss alone: this was sufficient on many environments but not on cheetah. Caught by reading the papers behind each sentence.

**Files:** `notes/rl_mpc_synthesis.md`

### C56 — Evidence for SSM world models is mixed, not missing

**Was:** “offer a theoretically principled but empirically unproven path forward”; “no existing work combining SSM-learned dynamics with MPC optimization despite the natural fit”; “the absence of formal stability certificates for SSM world models”; “limited testing beyond Atari and DMC benchmarks”

**Now:** “World models with SSMs or with linear (Koopman) latent dynamics have growing but mixed evidence.”; “Koopman models have been used inside MPC since Korda and Mezić (*Automatica* 93:149–160, 2018)”; “Stability results now cover stacks of time-invariant layers (Bonassi et al.), single selective layers”; “Tests have moved to hardware”

**Evidence:** Korda and Mezić (2018), doi:10.1016/j.automatica.2018.03.046; MamKO (ICLR 2025) and HaM-World (NeurIPS 2026); Cevaal, de Jong and Lazar (2026), doi:10.1109/OJCSYS.2026.3724785, run MPC with a Mamba model on a laboratory bench; Krinner et al., arXiv:2502.20168, fly a quadrotor. Stability: Bonassi et al., arXiv:2312.06211, Proposition 2; Zakwan (2026), Theorems 1 to 3; Andrieu et al., arXiv:2611.09217. A search in December 2026 found no stability result for MPC on the true plant with a trained S4, S5 or Mamba predictor. Caught by a literature search in December 2026.

**Files:** `notes/rl_mpc_synthesis.md`

### C57 — The factor of nine for R2I is a training step, and S4WM was tested without a policy

**Was:** “while running **up to 9× faster** than DreamerV3”; “achieve accurate generation up to 500 steps where RNNs and transformers fail”

**Now:** “with a training step **up to 9× faster** than DreamerV3's”; “generate accurately for up to 500 steps where RNNs and transformers fail, on offline data and without training a policy.”

**Evidence:** Samsami et al. (2024), arXiv:2403.04253; Deng et al. (2023), arXiv:2307.02064. The index rows of both papers are corrected in C92 and C93. Caught by reading both papers.

**Files:** `notes/rl_mpc_synthesis.md`

### C58 — The quotations on similarity come from a lecture abstract, not from Annaswamy's survey (2023)

**Was:** “concludes that both methods update parameters via "parametrized policy and gradient descent-like algorithms" with "a tremendous amount of similarity"”; “The connection is genuine, not superficial.” (essay). “Survey connecting classical adaptive control (MRAC, L1) to modern RL; identifies synergies and gaps” (index).

**Now:** “"Despite this commonality, there has been very little cross-fertilization between these methods."”; “a lecture abstract with the survey's title says of adaptive control and RL” (essay). “Survey connecting classical adaptive control (MRAC) to modern RL; identifies synergies and gaps” (index).

**Evidence:** Annaswamy (2023), full text: neither quoted phrase occurs, and L1 adaptive control does not occur. Both phrases are in the abstract of a lecture by Annaswamy with the survey's title (https://www.cwi.nl/documents/199967/CWI-Annaswamy-abstract.pdf), where they compare adaptive control with RL. The sentence on similarity is older: Gaudio et al. (2019), arXiv:1904.05856, used it of adaptive control and machine learning. Caught by searching the survey for the quotation.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C59 — Adaptive control is not the ancestor of MPC and RL alike

**Was:** “## 7. Adaptive control is genuinely the ancestor of both communities”; “predate RL's formalization and do not use the term”

**Now:** “## 7. Adaptive and dual control posed RL's central questions first”; “only Ioannou and Sun is later than "Reinforcement Learning is Direct Adaptive Optimal Control" (Sutton, Barto and Williams 1991), since Åström and Wittenmark first appeared in 1989”; “That is priority, not descent”

**Evidence:** Of the three textbooks named, Åström and Wittenmark appeared in 1989 (second edition 1995) and Ioannou and Sun in 1996. Sutton, Barto and Williams: American Control Conference 1991, pp. 2143–2146. The survey of C58 names little exchange between the fields, not descent. Caught by comparing the years of publication.

**Files:** `notes/rl_mpc_synthesis.md`

### C60 — RL's regret bounds are often finite-time, and the asymptotic ones came from adaptive control

**Was:** “provides asymptotic optimality guarantees (regret bounds)”

**Now:** “Regret bounds are not a third difference: those of RL are often finite-time, but asymptotic ones for linear systems were proved for self-tuning regulators (Lai and Wei 1987; Guo 1995).”

**Evidence:** Lai and Wei (1987), doi:10.1137/0325026; Guo (1995), doi:10.1016/0005-1098(94)00127-5. Caught by a search for regret results in adaptive control.

**Files:** `notes/rl_mpc_synthesis.md`

### C61 — Heirung et al. approximate dual control; they do not derive the optimal combination

**Was:** “derive a dual MPC that optimally combines probing with nominal control”

**Now:** “Written out, that expectation contains the predicted parameter covariance, so the controller is rewarded for learning without an added exploration term.”; “in the authors' words it "does not recover the dynamic programming solution,"”

**Evidence:** Heirung et al. (2017), doi:10.1016/j.automatica.2017.01.030, full text. Caught by reading the paper.

**Files:** `notes/rl_mpc_synthesis.md`

### C62 — BP-MPC tunes an MPC between runs; it is not adaptive MPC

**Was:** “effectively using gradient descent to tune MPC, as Gros and Zanon proposed from the RL side”; “modern adaptive MPC (Heirung, Parsi, Zuliani)”

**Now:** “tunes MPC parameters from one closed-loop run to the next by backpropagation through given dynamics, with no parameter estimation and no probing.” The conclusion names only Heirung et al. and Parsi et al. as dual adaptive MPC.

**Evidence:** Zuliani, Balta and Lygeros (2025), doi:10.1109/tac.2025.3545767. Caught by reading the paper.

**Files:** `notes/rl_mpc_synthesis.md`

### C63 — Recht's survey does not speak for adaptive control

**Was:** “model-based approaches (closer to adaptive control) are more sample-efficient”; “The implication: adaptive control's structural assumptions buy efficiency; RL's generality costs samples.”

**Now:** “compared model-based and model-free methods on simulated LQR examples with unknown dynamics.”; the survey “has steered clear of a much harder problem: adaptive control.”

**Evidence:** Recht (2019), arXiv:1806.09460v2, section 7.2, for the second quotation. On its double integrator the model-free method LSPI does as well as the model-based one. The asymptotic gap is proved in Tu and Recht (COLT 2019). Caught by searching the survey for adaptive control.

**Files:** `notes/rl_mpc_synthesis.md`

### C64 — A cumulative objective does not set economic MPC apart

**Was:** “making it structurally identical to RL's cumulative reward maximization”

**Now:** “which makes its kinship with RL's cumulative reward easy to see, although tracking MPC minimizes a cumulative cost as well.”

**Evidence:** By definition: tracking MPC also minimizes a sum of stage costs over the horizon. What differs is the meaning of the stage cost. Caught by comparing the two definitions.

**Files:** `notes/rl_mpc_synthesis.md`

### C65 — Absence of criticism was asserted and explained without a source

**Was:** “No published papers directly critique or reject the unification thesis. This likely reflects Bertsekas's stature”

**Now:** “No paper found by December 2026 criticizes the 2024 paper by name. A preprint by Chang (arXiv:2112.02177, 2021) criticizes the earlier, rollout form of the argument by name”; “Limits of the general Newton argument are noted by Santos and Rust”

**Evidence:** Santos and Rust (2004), doi:10.1137/S0363012902399824: for finite problems “the quadratic convergence bound is not effective”. Grand-Clément, arXiv:2104.10677, notes that the Bellman operator is not differentiable. Nothing supports the guess about the author's reputation. Caught by looking for a source of the explanation.

**Files:** `notes/rl_mpc_synthesis.md`

### C66 — “On a conceptual level” is said of Görges (2017), not of Bertsekas

**Was:** “notes that Bertsekas's work "shows relations between MPC and RL on a conceptual level"”

**Now:** “credits Bertsekas's textbook *Reinforcement Learning and Optimal Control* (2019) with "a unified mathematical framework"”

**Evidence:** Reiter et al., arXiv:2502.02133v1: “The author of [8] shows relations between MPC and RL on a conceptual level”, and [8] is Görges (2017). The published version, doi:10.1016/j.arcontrol.2026.101045, names Görges. Caught by looking up the reference number.

**Files:** `notes/rl_mpc_synthesis.md`

### C67 — For general problems the 2024 paper names *Rollout* and *Abstract Dynamic Programming*; for convergence rates it names Appendix A of *Lessons from AlphaZero*

**Was:** “(*Lessons from AlphaZero*, Athena Scientific, 2022; *Abstract Dynamic Programming*, 2022)” as the monographs to which the 2024 paper defers its formal proofs.

**Now:** “refers to two monographs (*Rollout, Policy Iteration, and Distributed Reinforcement Learning*, 2020; *Abstract Dynamic Programming*, 2022), the second of which contains no superlinear rate theorem.”; “to Appendix A of *Lessons from AlphaZero*, which proves a local quadratic rate for finitely many states and controls.”

**Evidence:** Bertsekas (2024): “a more demanding mathematical treatment that is based on the machinery of abstract DP; see the books [Ber20], [Ber22b]”, where [Ber20] is the *Rollout* book. For a convergence analysis of the nondifferentiable form of Newton's method and for superlinear bounds, footnote 5 (footnote 7 in arXiv v3) and section 2.3 refer to Appendix A of *Lessons*. Caught by looking up the references.

**Files:** `notes/rl_mpc_synthesis.md`

### C68 — Footnote 5 of the 2024 paper was quoted without its second half

**Was:** “necessitating generalized Newton methods from the nonlinear analysis literature”

**Now:** “goes on to say that Newton's method has been extended to nondifferentiable equations "in a form that is perfectly adequate to support theoretically the DP/RL/MPC setting"”

**Evidence:** Bertsekas (2024), footnote 5 (footnote 7 in arXiv v3). The essay adds that the second half needs a norm and hypotheses, with the example of C4. Caught by reading the footnote to its end.

**Files:** `notes/rl_mpc_synthesis.md`

### C69 — “Small and often negligible” holds within the region of convergence

**Was:** “makes the performance error "small and often negligible."”

**Now:** “makes the performance error "small and often negligible" within the region of convergence of Newton's method.”

**Evidence:** Bertsekas (2024), section 1.6(c), states this condition. Caught by reading the sentence around the quotation.

**Files:** `notes/rl_mpc_synthesis.md`

### C70 — Grüne does not say that dynamic programming is only a proof technique

**Was:** “but frames DP as a **proof technique**, not a design methodology”

**Now:** “This essay reads that as DP serving as a **proof technique** rather than a design methodology; the second half of the reading is an inference, not Grüne's statement.”

**Evidence:** Grüne (2019), *Handbook of Model Predictive Control*, pp. 29–52: the equations “can be used as the basis of numerical algorithms”, and the chapter uses them “as tools for the analysis of the performance of the MPC algorithm”. Caught by reading the chapter.

**Files:** `notes/rl_mpc_synthesis.md`

### C71 — MPC solvers do use a dynamic programming recursion

**Was:** “MPC is solved via online numerical optimization (SQP, interior-point methods), not DP recursions.”; “treats DP as a proof tool, not a design paradigm”

**Now:** “by online optimization, with sequential quadratic programming (SQP) or interior-point methods, whose structured linear algebra is often itself a Riccati, that is DP, recursion (Section 8.8.3).”; “agrees with Bertsekas on what MPC computes.”; “uses DP mainly as a tool of analysis, and its solvers use DP as linear algebra, in the Riccati recursion.”

**Evidence:** Rawlings, Mayne and Diehl (2017), section 8.8.3: the Riccati recursion “can easily be derived by dynamic programming arguments” and can be used inside an interior-point method. Section 2.3: “MPC is best regarded as a practical means of implementing the DP solution”. Caught by reading the section of the textbook.

**Files:** `notes/rl_mpc_synthesis.md`

### C72 — LeCun's prediction about language models is open until 2028 to 2030

**Was:** “**On LLMs, LeCun has been significantly wrong** — at least in the medium term.”; “"nobody in their right mind will be using LLMs like the ones we have today within 3–5 years" has not been borne out”; “could never learn basic physical reasoning has been challenged by modern models.”

**Now:** “**On LLMs, LeCun's predictions are still open.**”; “That prediction runs to 2028–2030.”; “will never learn that an object on a table moves when the table is pushed (Lex Fridman Podcast #258, January 2022).”

**Evidence:** TechCrunch, 23 January 2025: the paradigm has a shelf life of “probably three to five years”, and “within five years, nobody in their right mind would use them anymore, at least not as the central component of an AI system”. The old text merged two sentences into one quotation and left out the condition. Caught by looking up date and wording of the quotation.

**Files:** `notes/rl_mpc_synthesis.md`

### C73 — V-JEPA reached 81.9% on Kinetics-400, two points above earlier video models

**Was:** “(82.1% on Kinetics-400, +4 points over prior best)”

**Now:** “reached 81.9% on Kinetics-400 under frozen evaluation, 2 points above the best earlier video model evaluated the same way and 1.5 points below the image model DINOv2.”

**Evidence:** Bardes et al. (2024), arXiv:2404.08471, abstract and result tables; DINOv2, an image model, reaches 83.4% there. Caught by reading the result tables.

**Files:** `notes/rl_mpc_synthesis.md`

### C74 — The robot planning of V-JEPA 2 uses a separate model and few trials

**Was:** “demonstrated initial robotics planning capabilities, bringing JEPA closer to the full cognitive architecture” (essay). “V-JEPA 2: unified video model for perception, prediction, and action; enables planning from video” (index).

**Now:** “A separate action-conditioned model, trained on less than 62 hours of robot video, then planned toward image goals: over ten trials per task in each of two laboratories it succeeded in 65% and 25% on two grasping tasks and in 80% and 65% on pick-and-place with sub-goal images.” (essay). “robot planning uses a separate action-conditioned model trained on less than 62 h of robot video, tested in ten trials per task in each of two labs” (index).

**Evidence:** Assran et al. (2025), arXiv:2506.09985, Table 2; the percentages are means over the two laboratories. Caught by reading Table 2.

**Files:** `notes/rl_mpc_synthesis.md`, `references/paper_index.md`

### C75 — I-JEPA does not prove that its representation cannot collapse

**Was:** “I-JEPA: predicts latent representations rather than pixels; avoids representation collapse”

**Now:** “an asymmetric, slowly updated target encoder prevents collapse in practice”

**Evidence:** Assran et al. (2023), arXiv:2301.08243, section 2: the asymmetry between the encoders is a design choice that works in experiments. Caught by reading section 2.

**Files:** `references/paper_index.md`

### C76 — Hierarchical latent planning has been demonstrated

**Was:** “no published evidence demonstrates it works as proposed”; “results remain at least one year away”; “consistently overestimates the timeline for alternatives to displace incumbents”

**Now:** “Hierarchical planning in a learned latent space now has evidence too: HWM (arXiv:2604.03208, April 2026) plans without a reward in simulation and on a real robot arm, and H-JEPA (arXiv:2610.06805) learns a separate latent space per level.”; “LeCun told journalists that the company would spend its first year entirely on research and development (The Next Web, 10 March 2026).”; “It does not show whether the timing is right”

**Evidence:** The two papers. The Next Web, 10 March 2026: “LeCun acknowledged to journalists this week that the company would spend its first year focused entirely on research and development.” That is a plan for the company, not a date for results. For the third quotation there is no evidence either way: the only dated prediction in the essay is still open (C72). Caught by a search for work after the essay was written.

**Files:** `notes/rl_mpc_synthesis.md`

### C77 — A sentence on the remaining gap in robotics had no source

**Was:** “The practical gap is narrowing but remains significant for contact-rich robotics and safety-critical domains.”

**Now:** Deleted from the section on decision-aware models.

**Evidence:** The sentence named no measure of the gap and no source, and none was found. Caught by looking for a source.

**Files:** `notes/rl_mpc_synthesis.md`

### C78 — The 2013 DQN paper has no target network; that came in 2015

**Was:** “off-policy Q-learning with experience replay and a periodically-updated target network.”; “both tricks were introduced in Mnih 2013, formalized in Mnih 2015.”; “when paired with experience replay + target network”; “(stabilizes bootstrap target) as the two key tricks that make off-policy deep value learning work.”; “The 2013/2015 Mnih architecture using a CNN + experience replay + target network”; “+ target network for deep Q-learning on Atari raw pixels; Mnih 2015” (dossier 02). “DQN: experience replay + target networks stabilize deep Q-learning; Atari from pixels” (index).

**Now:** “It has no separate target network; that came with the 2015 paper.” (dossier 02). “First DQN: Q-learning with a convolutional network and experience replay on seven Atari games, from raw pixels; no target network”; “DQN as it is used today: a separate target network added to experience replay” (index, now two rows).

**Evidence:** Mnih et al. (2013), arXiv:1312.5602, Algorithm 1, computes the target with the current parameters. Mnih et al. (2015), doi:10.1038/nature14236: “every C updates we clone the network Q to obtain a target network”. The index had joined the number of the first paper to the title of the second. Caught by reading the algorithm of each paper.

**Files:** `references/paper_index.md`, `references/dossiers/02_dqn_family/agent_index/01_origin_and_corrections.md`, `references/dossiers/02_dqn_family/agent_index/README.md`, `references/dossiers/02_dqn_family/dossier/01_origin_and_corrections.md`, `references/dossiers/02_dqn_family/research_plan.md`

### C79 — DQN exceeded 75% of a professional tester's score on 29 of 49 games

**Was:** “Reaches super-human performance (>75% of professional tester score) on the majority of 49 games”; “and demonstrates super-human performance on the majority, using identical hyperparameters across all games.”; “quantifies stability gains from periodic target-network updates.”

**Now:** “Reaches more than 75% of a professional human tester's score on 29 of 49 games”; “Introduces the periodically updated target network (stabilizes the bootstrap target) and measures its effect together with replay;”

**Evidence:** Mnih et al. (2015): “achieving more than 75% of the human score on more than half of the games (29 games”. A score of 75% of a human's is not superhuman. Caught by reading the sentence behind the claim.

**Files:** `references/dossiers/02_dqn_family/agent_index/01_origin_and_corrections.md`, `references/dossiers/02_dqn_family/dossier/01_origin_and_corrections.md`

### C80 — TD-MPC2: 104 tasks for the hyperparameters, 80 tasks for the 317M-parameter agent

**Was:** “Single 317M-param world model across 104 tasks; no task-specific tuning” (index). “TD-MPC2: 317M-param agent, 104 tasks, single hyperparameters.” (list of repositories).

**Now:** “One set of hyperparameters on 104 tasks, with one agent per task; separately, one 317M-parameter agent on 80 tasks”

**Evidence:** Hansen et al. (2024), arXiv:2310.16828, abstract: “a single 317M parameter agent to perform 80 tasks”. Two results had been merged. The essay had them right. Caught by comparing the index with the abstract and with the essay.

**Files:** `references/paper_index.md`, `references/upstream_repos.md`

### C81 — TD-MPC plans with a hybrid of MPPI and CEM, LOOP does not use MPPI, and MPPI's information-theoretic derivation is a later paper

**Was:** “Information-theoretic sampling-based MPC:”; “Defines the algorithm TD-MPC, LOOP, POLO, and most learned-model planning systems use as their inference-time optimizer.” (dossier 08). “uses it for short-horizon CEM trajectory optimization while a TD-learned terminal value function” (dossier 07).

**Now:** “Defines the path-integral planner that POLO uses, and that TD-MPC uses in a hybrid form with CEM; LOOP uses iterative importance sampling around an actor prior instead.” (dossier 08). “sampling-based planning (MPPI adapted with CEM-style top-k elites)” (dossier 07).

**Evidence:** Text search of the four papers. arXiv:1509.01149 contains no information-theoretic derivation; that is Williams et al. (2018), arXiv:1707.02342. TD-MPC, arXiv:2203.04955, equations (3) and (4), combines the best k samples with weights exponential in the return. Caught by a contradiction between dossiers 07 and 08, then a text search of the four papers.

**Files:** `references/dossiers/07_model_based_rl/agent_index/02_latent_world_models.md`, `references/dossiers/07_model_based_rl/dossier/02_latent_world_models.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/02_td_mpc_family.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/02_td_mpc_family.md`

### C82 — TOLD is the whole learned model of TD-MPC, not its encoder, and it never had a decoder

**Was:** “TD-MPC's encoder; learns a latent representation optimized for value prediction rather than reconstruction.”; “Replaces the TOLD encoder with an implicit (decoder-free) world model”; “TD-MPC scales the architecture with implicit world models and a TOLD encoder”; “and a discrete-Gaussian reward / value parameterization for robustness.”

**Now:** “TD-MPC's whole learned model, with five parts (encoder, latent dynamics, reward, value, policy) and no decoder.”; “heads trained by discrete regression (soft cross-entropy) in a log-transformed space.”

**Evidence:** Hansen et al. (2022), arXiv:2203.04955: “Our proposed TOLD consists of five learned components”. Hansen et al. (2024), arXiv:2310.16828: reward and value prediction is “a discrete regression (multiclass classification) problem in a log-transformed space”. Caught by reading both papers.

**Files:** `references/dossiers/08_mpc_rl_hybrids/agent_index/02_td_mpc_family.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/README.md`

### C83 — An infeasible predictive safety filter shortens its horizon and falls back on the terminal controller

**Was:** “subject to a recursively feasible terminal safe set; if no safe trajectory exists, the proposed action is filtered.”

**Now:** “If the problem is infeasible it is solved again with a shortened horizon, and in the end the terminal safety controller takes over.”

**Evidence:** Wabersich and Zeilinger (2021), Automatica 129, 109597, arXiv:1812.05506, algorithm. The recursive feasibility belongs to this procedure, not to the terminal set. Caught by reading the algorithm.

**Files:** `references/dossiers/08_mpc_rl_hybrids/agent_index/04_safe_rl_via_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/04_safe_rl_via_mpc.md`

### C84 — That L1 adaptive control decouples adaptation rate from robustness is its authors' claim, and it is disputed

**Was:** “inserts a low-pass filter between the adaptive law and the plant input, decoupling adaptation rate from robustness.”; “adaptation rate from robustness by inserting a”; “"What is L1 adaptive control's main advantage over MRAC?"”; “low-pass-filtered architecture decouples”; “the filter decouples adaptation rate from robustness via a small-gain (L1-norm) condition.”; “gives a priori transient-performance bounds and decouples adaptation rate from robustness.”; “The filter allows the adaptation gain to be arbitrarily large while a small-gain (L1-norm) condition on the filter + plant guarantees”

**Now:** “Its authors claim that this decouples the adaptation rate from robustness; Ioannou et al. (2014) and Ortega & Panteley (2016) dispute the claim (see D4).” The two critical papers now have entries of their own in the dossier.

**Evidence:** Ioannou et al. (2014), doi:10.1109/TAC.2014.2318871, abstract: the filter “deteriorates the performance and robust stability margin bounds compared to standard MRAC”. Ortega and Panteley (2016), doi:10.1109/MCS.2015.2495023, argue that the adaptation is unnecessary in the scheme. Caught by searching for refereed criticism.

**Files:** `references/dossiers/10_adaptive_control/agent_index/04_l1_adaptive_control.md`, `references/dossiers/10_adaptive_control/agent_index/README.md`, `references/dossiers/10_adaptive_control/dossier/04_l1_adaptive_control.md`, `references/dossiers/10_adaptive_control/research_plan.md`

### C85 — The AirSTAR paper reports a flight test; that it was the first is not supported

**Was:** “Reports the first flight test of a direct all-adaptive controller”; “First reported successful flight test of a direct all-adaptive controller”

**Now:** “Reports a flight test of a direct all-adaptive controller with pilot in the loop on a subscale jet transport.”

**Evidence:** The abstract of Gregory et al. (2010), NASA Technical Reports Server record 20100033219, does not say “first”. The full text, in the same record, makes no claim of priority either. Caught by comparing the claim with the abstract.

**Files:** `references/dossiers/10_adaptive_control/agent_index/04_l1_adaptive_control.md`, `references/dossiers/10_adaptive_control/dossier/04_l1_adaptive_control.md`

### C86 — Dual control is as old as the first MRAC work, not older

**Was:** “1960s dual-control formulation predates”; “predates and conceptually contains MRAC / STR”; “Formulates stochastic optimal control with unknown parameters as a dynamic program over information states, exposing the inherent”

**Now:** “It is contemporary with the first MRAC work and predates the STR; both can be read as approximations that drop the probing component.”; “Part I introduces the idea and formulates the problem; Part II gives the general algorithm, a dynamic program over information states.”

**Evidence:** The dossier's own page on MRAC dates its beginning to 1958 (Whitaker); Feldbaum's four parts appeared in 1960 and 1961, the self-tuning regulator in 1973. Abstracts of Part I and Part II: https://www.mathnet.ru/eng/at12624 and https://www.mathnet.ru/eng/at12665. Caught by comparing two pages of the same dossier.

**Files:** `references/dossiers/10_adaptive_control/agent_index/05_dual_control_and_bridges.md`, `references/dossiers/10_adaptive_control/dossier/05_dual_control_and_bridges.md`

### C87 — Actor-Critic MPC learns the cost of an MPC layer, not a terminal value

**Was:** “Augments MPC with learned value function as terminal cost; bridges optimality gap”

**Now:** “Differentiable MPC as the last layer of a PPO-trained actor; a network outputs its cost; input bounds but no state constraints”

**Evidence:** Romero et al., arXiv:2306.09852: “a neural cost map where the Qk and pk terms are the output of the neural network layers preceding the differentiable MPC block”. The critic is a separate network. Caught by reading the paper.

**Files:** `references/paper_index.md`

### C88 — Cost-matching MPC uses no demonstrations

**Was:** “Learns MPC cost from RL demonstrations; applies to humanoid locomotion”

**Now:** “Fits the MPC's cost-to-go to returns measured along recorded closed-loop trajectories, without re-solving the MPC problem during training; no demonstrations; simulation only”

**Evidence:** arXiv:2603.28243, abstract: the parameters are updated “to minimize the discrepancy between MPC-predicted values and measured returns”. The trajectories come from the MPC policy itself. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C89 — “Generalized LQR” allows only linear equality constraints

**Was:** “Extends LQR beyond quadratic costs; convex formulation with constraints”

**Now:** “Extends LQR to "extended quadratic" costs, a quadratic plus the indicator function of an affine set; the constraints are linear equalities only”

**Evidence:** Barratt and Boyd (2022), arXiv:1811.00168. Input bounds and other inequalities are not covered. Caught by resolving the identifier and reading the abstract.

**Files:** `references/paper_index.md`

### C90 — cvxpylayers is not the basis of most differentiable MPC codes, and it no longer ships TensorFlow

**Was:** “integrates with CVXPY for PyTorch and TensorFlow.”; “underlies most modern differentiable-MPC implementations that go beyond box-constrained iLQR.”

**Now:** “TensorFlow in the 2019 paper; version 1.3.0 (2026-11) ships PyTorch, JAX and MLX.”; “Current differentiable-MPC codes have their own solvers”

**Evidence:** The package cvxpylayers 1.3.0 of 2026-11-16. The papers or repositories of acados, DiffMPC, TurboMPC, WarpMPC and mpc.pytorch each describe a solver of their own. Caught by inspecting the package and reading the solver papers.

**Files:** `references/dossiers/08_mpc_rl_hybrids/agent_index/03_differentiable_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/03_differentiable_mpc.md`

### C91 — Drama does not match the large DreamerV3, and the 40% has no source

**Was:** “Mamba world model matches DreamerV3 with 40% fewer parameters; SSM recurrence for latent dynamics”

**Now:** “Mamba-2 world model with 7M parameters; Atari100k human-normalised mean 105 % (median 27 %), below the 200M DreamerV3 (125 %/49 %) and above a 12M DreamerV3 (37 %/7 %); trains on a laptop GPU”

**Evidence:** arXiv:2410.08893, full text: three model sizes with these scores; the authors write that their model “does not demonstrate a decisive advantage”. The number 40% does not occur in the comparison. Caught by reading the result tables.

**Files:** `references/paper_index.md`

### C92 — R2I means “Recall to Imagine”; reverse imagination does not exist in the paper

**Was:** “Recurrent imagination with reverse imagination for credit assignment over long horizons”

**Now:** “R2I (Recall to Imagine): an S5-style SSM replaces DreamerV3's GRU; best on memory tasks, above human level on Memory Maze up to 13x13, comparable to DreamerV3 on Atari and DMC, up to 9x faster training steps”

**Evidence:** Samsami et al. (2024), arXiv:2403.04253, full text: the words “reverse” and “backward” do not occur. Caught by a text search for the word in the paper.

**Files:** `references/paper_index.md`

### C93 — S4WM was not tested on Atari and trains no policy

**Was:** “S4WM: S4 world model competitive with GRU/Transformer on Atari; better long-term predictions”

**Now:** “S4WM: the S4 world model beats RSSM and Transformer-XL on offline long-horizon generation, and on recall when the context is long (Transformer-XL recalls better when it is short), in Memory Maze and MiniGrid; no Atari and no trained policy, only a skill-level MPC demonstration”

**Evidence:** Deng, Park and Ahn (2023), arXiv:2307.02064: “Atari” occurs only in the bibliography. After 500 generated steps in Four Rooms the image error is 44.0, against 219.4 (RSSM) and 224.4 (Transformer-XL). Caught by a text search for Atari in the paper.

**Files:** `references/paper_index.md`

### C94 — The factor of ten is world-model training time, not imagination

**Was:** “SSM world models enable 10x faster imagination rollouts versus RNN-based Dreamer variants”

**Now:** “S5 world model in DreamerV3: world-model training up to 10x faster, full training loop up to 4x; the model rollouts on which the policy is trained stay sequential, because each action depends on the state before it”

**Evidence:** Krinner et al. (2025), arXiv:2502.20168, abstract: “reducing the world model training time by up to 10 times, and the overall MBRL training time by up to 4 times”. The paper says that imagination “cannot be parallelized”. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C95 — PETS: 8 times fewer samples than SAC and 125 times fewer than PPO, on one task

**Was:** “PETS: ensemble of probabilistic NNs for planning; competitive with model-free in 100x fewer samples”

**Now:** “PETS: ensemble of probabilistic networks for planning; on half-cheetah, 8 times fewer samples than SAC and 125 times fewer than PPO”

**Evidence:** Chua et al. (2018), arXiv:1805.12114, abstract: “8 and 125 times fewer samples than Soft Actor Critic and Proximal Policy Optimization respectively on the half-cheetah task”. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C96 — The 3 to 5 times gain is over model-free learning in general, not over PPO or SAC

**Was:** “sample-efficiency gains over PPO on MuJoCo swimmer/cheetah/hopper/ant locomotion using a small deterministic NN dynamics model + trajectory shooting;”; “sample-efficiency gains over PPO/SAC on MuJoCo locomotion”

**Now:** “sample-efficiency gains over purely model-free learning on MuJoCo swimmer/cheetah/hopper/ant for the hybrid, in which the model-based controller initializes a model-free learner;”

**Evidence:** Nagabandi et al. (2018), arXiv:1708.02596, abstract. The gain belongs to the hybrid algorithm, not to the pure model-based controller; SAC was published later. Caught by reading the abstract.

**Files:** `references/dossiers/07_model_based_rl/agent_index/01_classical_dyna_and_dynamics_learning.md`, `references/dossiers/07_model_based_rl/dossier/01_classical_dyna_and_dynamics_learning.md`

### C97 — DreamerV2 was the first to reach human level by learning behavior inside the model

**Was:** “DreamerV2: discrete latent representations; first world model to match model-free on Atari”

**Now:** “DreamerV2: discrete latents; first agent with human-level performance on the Atari benchmark of 55 tasks that learns its behaviour inside a separately trained world model”

**Evidence:** Hafner et al. (2021), arXiv:2010.02193, abstract. MuZero, which searches with a learned model, was above human level on average before (C36). Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C98 — IRIS was not compared with methods trained on 50 million frames

**Was:** “IRIS: autoregressive Transformer world model; 2 hours of game-play matches 50M frame methods”

**Now:** “IRIS: autoregressive Transformer world model; after 2 hours of play, mean human-normalised score 1.046 and better than humans on 10 of 26 games, the best at the time among methods without lookahead search”

**Evidence:** Micheli, Alonso and Fleuret (2023), arXiv:2209.00588, abstract: “a new state of the art for methods without lookahead search”. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C99 — PixelBrax runs end to end on the GPU; it does not claim to be differentiable

**Was:** “Continuous control from pixels entirely in JAX; end-to-end differentiable”

**Now:** “Continuous control from pixels in JAX, with physics, rendering and training all on the GPU”

**Evidence:** arXiv:2502.00021, text search: “end-to-end on the GPU” occurs, a claim of differentiability does not. Caught by a text search of the paper.

**Files:** `references/paper_index.md`

### C100 — Dueling networks improve policy evaluation when actions have similar values

**Was:** “Separate value and advantage streams improve sample efficiency on Atari”

**Now:** “Separate value and advantage streams improve policy evaluation when many actions have similar values”

**Evidence:** Wang et al. (2016), arXiv:1511.06581, abstract: “better policy evaluation in the presence of many similar-valued actions”. Sample efficiency is not claimed. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C101 — The Rubik's cube result: a recurrent policy, a classical solver, 20% full scrambles

**Was:** “Automatic domain randomization enables sim-to-real transfer for dexterous manipulation”

**Now:** “Automatic domain randomization with a recurrent policy transfers cube manipulation to a real hand; a conventional solver computes the sequence of face turns and the policy only carries it out”

**Evidence:** OpenAI et al. (2019), arXiv:1910.07113, Table 6. Caught by reading Table 6.

**Files:** `references/paper_index.md`

### C102 — Dynamics randomization and DeepMimic are two papers, and neither shows imitation on a robot

**Was:** “DeepMimic: dynamics randomization + reference motion enables physical robot imitation”

**Now:** “Randomized dynamics plus a recurrent policy trained only in simulation: puck pushing on a real arm in 89% of 28 trials; without memory 67% of 12, and without memory or randomization none of 10”; “RL that imitates reference motion clips yields simulated characters with dynamic skills; no physical robot and no dynamics randomization”

**Evidence:** Peng et al. (2018), arXiv:1710.06537, Table II, and DeepMimic, arXiv:1804.02717, abstract. The index had given the first paper the number and half the description of the second (C132). Caught by resolving the identifier.

**Files:** `references/paper_index.md`

### C103 — Visual randomization transferred an object detector, not a control policy

**Was:** “Randomizing visual parameters in sim enables zero-shot real-world transfer”

**Now:** “Randomizing textures and lighting in simulation transfers an object detector (error about 1.5 cm), which was then used for grasping; not a control policy”

**Evidence:** Tobin et al. (2017), arXiv:1703.06907, abstract. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C104 — The Shadow Hand result of 2018 depended on a policy with memory

**Was:** “PPO + domain randomization on Shadow Hand; precursor to Rubik's cube work”

**Now:** “PPO, domain randomization and a policy with memory on a Shadow Hand: median 13 consecutive rotations against 3 to 3.5 for policies without memory”

**Evidence:** OpenAI et al. (2018), arXiv:1808.00177, Table 5 (ten trials per policy on the robot). Caught by reading Table 5.

**Files:** `references/paper_index.md`

### C105 — RL learns model-error terms inside a quadratic program

**Was:** “Combines control Lyapunov functions and control barrier functions with model-free RL”

**Now:** “RL learns the model-error terms in the Lyapunov and barrier constraints of a quadratic-program controller”

**Evidence:** Choi, Castañeda, Tomlin and Sreenath (2020), arXiv:2004.07584. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C106 — The review of Gu et al. is organized by five questions, not by the listed methods

**Was:** “Comprehensive taxonomy of safe RL: constrained MDPs, Lyapunov methods, barrier functions, shielding”

**Now:** “Review of safe RL organised by five deployment questions ("2H3W"), with sample complexity and benchmarks”

**Evidence:** Gu et al. (2024), arXiv:2205.10330, abstract. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C107 — The survey on constrained MDPs is mainly about expected cost, not about safety in every state

**Was:** “Constrained MDP formulation for safe RL; Lagrangian and primal-dual approaches | 2025”

**Now:** “mainly constraints on expected cumulative cost, with state-wise constraints and shields treated briefly”

**Evidence:** Kushwaha, Ravish, Lamba and Kumar (2025), arXiv:2505.17342v2. A bound on expected cost does not keep a single trajectory safe. Caught by reading the survey.

**Files:** `references/paper_index.md`

### C108 — Henderson et al. do not rank seeds above algorithms

**Was:** “Hyperparameters, seeds, and codebases cause more variance than algorithm differences”

**Now:** “Shows how non-determinism, seeds, hyperparameters and codebases make reported results hard to compare”

**Evidence:** Henderson et al. (2018), arXiv:1709.06560, abstract: “We illustrate the variability in reported metrics and results when comparing against common baselines”. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C109 — MAPPO is PPO with a centralized critic, tested on four testbeds

**Was:** “MAPPO: simple PPO with parameter sharing matches specialized MARL algorithms on SMAC”

**Now:** “MAPPO: PPO with a centralized critic is competitive with off-policy methods on four cooperative testbeds”

**Evidence:** Yu et al. (2022), arXiv:2103.01955, abstract: “surprisingly strong performance in four popular multi-agent testbeds”. Caught by reading the abstract.

**Files:** `references/paper_index.md`

### C110 — QMIX was the state of the art in 2018, against two baselines

**Was:** “QMIX: factorized Q-function with monotonicity constraint; SOTA on StarCraft micromanagement”

**Now:** “outperformed independent Q-learning and value decomposition networks on StarCraft II micromanagement in 2018”

**Evidence:** Rashid et al. (2018), arXiv:1803.11485. Later comparisons of PPO and value factorization disagree with one another, for example Papoudakis et al., arXiv:2006.07869, and Yu et al., arXiv:2103.01955. Caught by comparing the claim with later benchmarks.

**Files:** `references/paper_index.md`

### C111 — MADDPG has one critic per agent and did not introduce the paradigm

**Was:** “MADDPG: centralized training + decentralized execution paradigm for multi-agent continuous control”

**Now:** “MADDPG: one centralized critic per agent with decentralized actors, for cooperative and competitive particle-world tasks”

**Evidence:** Lowe et al. (2017), arXiv:1706.02275. The QMIX paper credits centralized training with decentralized execution to Oliehoek et al. (2008) and to Kraemer and Banerjee (2016). Caught by reading the paper.

**Files:** `references/paper_index.md`

### C112 — POLO assumes a known model

**Was:** “Combines local trajectory optimization (MPC with a known or learned model)”

**Now:** “Combines local trajectory optimization (MPC with a known model)”

**Evidence:** Lowrey et al. (2019), arXiv:1811.01848: the paper assumes an accurate internal model and leaves learning it to future work. Caught by reading the paper.

**Files:** `references/dossiers/08_mpc_rl_hybrids/agent_index/02_td_mpc_family.md`

### C113 — PETS, MBPO and VaGraM were not evaluated on the DeepMind Control Suite

**Was:** “Dreamer (v1/v2/v3), PETS, MBPO, TD-MPC primary benchmark for continuous control.” (dossier 07). “Continuous-control evaluation for VAML / VaGraM / value-equivalent model-learning methods.” (dossier 09).

**Now:** “PETS and MBPO were evaluated on other MuJoCo tasks: PETS on its own cartpole, pusher and reacher and on half-cheetah, MBPO on the standard Gym locomotion tasks.” (dossier 07). “VaGraM was evaluated on Gym tasks (Pendulum, Hopper and the MuJoCo suite), not here.” (dossier 09).

**Evidence:** The experiments sections of arXiv:1805.12114, arXiv:1906.08253 and arXiv:2204.01464. Caught by comparing the lists with the experiments of each paper.

**Files:** `references/dossiers/07_model_based_rl/dataset_index/01_substrates.md`, `references/dossiers/09_decision_aware/dataset_index/01_substrates.md`

### C114 — D4RL has no Atari data, and its package is unmaintained

**Was:** “Adroit, kitchen, Flow, CARLA, Atari subset.”; “direct (via `env.get_dataset()`);” (dossiers 03 and 07). “and an Atari subset.”; “direct via `env.get_dataset()`; HuggingFace mirror also available;” (dossier 02). “CARLA + Atari subset.” (dossier 03). “Being deprecated in favor of Minari.” (list of repositories).

**Now:** “Flow and CARLA belong to the original D4RL and are not in Minari's `D4RL` namespace. No Atari.”; “the original package is unmaintained;” (dossier 07; dossiers 02 and 03 in the same sense). “Unmaintained; environments moved to Gymnasium, MiniGrid and Gymnasium-Robotics, datasets to Minari.” (list of repositories).

**Evidence:** README and file tree of the D4RL repository, read on 2026-12-23. AntMaze, PointMaze and MiniGrid were missing from the list of domains. Caught by reading the repository.

**Files:** `references/upstream_repos.md`, `references/dossiers/07_model_based_rl/dataset_index/01_substrates.md`, `references/dossiers/07_model_based_rl/dataset_ledger.yml`, `references/dossiers/02_dqn_family/dataset_index/02_offline_datasets.md`, `references/dossiers/02_dqn_family/dataset_index/README.md`, `references/dossiers/02_dqn_family/dataset_ledger.yml`, `references/dossiers/03_policy_gradient_ac/dataset_index/01_simulators_and_datasets.md`, `references/dossiers/03_policy_gradient_ac/dataset_index/README.md`, `references/dossiers/03_policy_gradient_ac/dataset_ledger.yml`

### C115 — The held text on adaptive control is by Sastry and Bodson, not by Ioannou and Sun

**Was:** “Robust Adaptive Control (834p) + Adaptive Control (196p) | Ioannou, Sun”; “Owned Ioannou-Sun (×2) + Liu / Yu-Jiang ADP” (list of books). “**Ioannou-Sun** (×2) + Liu/Jiang ADP.”; “(834p) + `ioannou_sun_adaptive_control.pdf` (196p) + Liu/Yu-Jiang ADP” (inventory). “Ioannou/Sun — Adaptive Control |” (wish list). The entry for *Adaptive Control: Stability, Convergence, and Robustness* named Petros A. Ioannou and Jing Sun as its authors and 1996 as its year.

**Now:** “| **Authors** | Shankar Sastry, Marc Bodson |”; “| **Year** | 1989 |”; “Adaptive Control: Stability, Convergence, and Robustness (196p) | Sastry, Bodson”; “Sastry/Bodson — Adaptive Control: Stability, Convergence, and Robustness”

**Evidence:** Title page of the linked file, https://my.ece.utah.edu/~bodson/acscr/acscr.pdf: Shankar Sastry and Marc Bodson, Prentice Hall, 1989. Ioannou and Sun wrote *Robust Adaptive Control* (1996), a different book that is also held. The name of the local file carries the wrong authors. Caught by opening the linked file.

**Files:** `references/books_to_acquire.md`, `references/reading_inventory.md`, `references/wish_list.md`

### C116 — “Reinforcement Learning and Optimal Control” is one volume, and no purchase is outstanding

**Was:** “- Bertsekas — RL+OC Vol I (~$90) → W19 (only 2019 draft present)”; “- Bertsekas — RL+OC Vol II (~$90) → W22”; “**Critical purchases** (block specific weeks):”; “- Khalil — Nonlinear Systems 3rd ed. (~$90) → blocks W14”; “- Slotine/Li — Applied Nonlinear Control (~$50) → W14 supplement” (wish list). “**Read**: Bertsekas RL+OC Vol I;” (`roadmap.md`, Week 19). “sets up the framework reused in Bertsekas RL+OC (Vol. II).” (dossier 01).

**Now:** “No purchase is outstanding and none blocks a week.”; “is one volume; the owned copy is the 268-page draft”; “The two-volume work by the same author is *Dynamic Programming and Optimal Control*”

**Evidence:** The publisher's page of *Reinforcement Learning and Optimal Control*: 2019, 388 pages, no volume number. `references/books_to_acquire.md` already said that no purchase is outstanding, and Week 14 has been written from other texts. Caught by opening the page of the publisher.

**Files:** `references/wish_list.md`, `roadmap.md`, `references/dossiers/01_tabular_dp/dossier/01_foundations_and_canon.md`

### C117 — Brax is no longer maintained, and its last release fails with JAX 0.10 or later

**Was:** “Differentiable simulation. PPO, SAC, ARS. Interactive Colab notebooks.” (list of repositories). “Interactive notebooks for PPO, SAC, ARS on simulated robotics tasks. Hardware-accelerated environments.” (courses). “as of v0.13.0 only brax/training is actively maintained; the physics engine is in soft-deprecation” (dossier 03). “GitHub: CleanRL, Stable-Baselines3, Brax, acados, CasADi, TD-MPC2” (watchlist).

**Now:** “**Unmaintained since 2026-12-05** (README); the last release, 0.14.2, fails with JAX 0.10 or later.” (list of repositories). “**Unmaintained since 2026-12-05**; the notebooks fail with JAX 0.10 or later.” (courses). “For new continuous-control work prefer MuJoCo MJX or an in-repo JAX environment.” (dossier 03).

**Evidence:** Brax README, notice of 2026-12-05: “`brax` is no longer being maintained”. Its PPO and SAC trainers stop with an AttributeError on JAX 0.10 (run on 2026-12-23). The old note of dossier 03 was right in May 2026. Caught by reading the README and running the trainers.

**Files:** `notes/watchlist.md`, `references/courses.md`, `references/upstream_repos.md`, `references/dossiers/03_policy_gradient_ac/dataset_ledger.yml`

### C118 — Search research-kb without a domain filter

**Was:** “- Domain: `reinforcement_learning` holds this curriculum's papers and books, control texts” (`CLAUDE.md`). “(`domain=reinforcement_learning`; judge hits by title — query expansion can drift off-domain).” (authoring playbook). “- **Why deferred**: the `reinforcement_learning` domain already holds this curriculum's” (deferred ideas).

**Now:** “Search **without** a domain filter: the textbooks are filed under `reinforcement_learning`, but” “most of the arXiv papers under another domain” (`CLAUDE.md`). “(no domain filter: most of the arXiv papers are filed under another domain; judge hits by” title or arXiv id, and check that the source has text (authoring playbook). A search without a hit does not show that a paper is missing.

**Evidence:** The domain recorded for each paper of the index, read on 2026-12-23. With the filter, a search could not find most of the arXiv papers that the index marks as held. Caught by a search that missed held papers.

**Files:** `CLAUDE.md`, `docs/AUTHORING_PLAYBOOK.md`, `docs/plans/active/DEFERRED_IDEAS.md`

### C119 — Seven classics are held as a record without text

**Was:** “dual-control set, Zames, DGKF, Dyna) are also in research-kb (checked 2026-12-05).” (inventory). “Original H-infinity formulation; sensitivity minimization as robust control criterion | 1981 | `[in-kb]` |” (index; the rows of Bellman, Pontryagin et al., Mayne 2014, Feldbaum, and Bar-Shalom and Tse had the same mark).

**Now:** “DGKF, Dyna) are also in research-kb with text. Seven classics have only a record there, without” text: Bellman 1957, Howard 1960, Feldbaum, Pontryagin et al. 1962, Bar-Shalom and Tse 1974, Zames 1981 and Mayne 2014 (inventory). The index marks its six rows “`[metadata-only]`”.

**Evidence:** The text behind each record, checked on 2026-12-24. A record with a title and no text cannot be searched, and reading it needs another copy. Howard 1960 is not a row of the index. Caught by opening the records.

**Files:** `references/paper_index.md`, `references/reading_inventory.md`

### C120 — The workstation runs with 128 GB of memory, not 256 GB

**Was:** “- **RAM**: 256 GB”; “- CPU: 64-core AMD Threadripper 3990X, 256 GB RAM.”; “The 64-core / 256 GB workstation is far more than the”; “trivial compute; the 64-core / 256 GB”

**Now:** “- **RAM**: 128 GB (the system reports 123.6 GiB)”; “- CPU: 64-core AMD Threadripper 3990X, 128 GB RAM.”; “The 64-core / 128 GB workstation is far more than the”; “trivial compute; the 64-core / 128 GB”

**Evidence:** `/proc/meminfo` on the machine: MemTotal 129620268 kB, which is 123.6 GiB. Whether more memory is installed and not recognized was not checked, because the module table needs administrator rights. Caught by reading the memory size from the system.

**Files:** `CLAUDE.md`, `references/evidence_matrix.md`, `roadmap.md`

### C121 — No dossier covers the core of Week 18, and RL Unplugged is in dossiers 02 and 03

**Was:** “Adjacent to `10_adaptive_control/`; robust and tube MPC in”; “Adjacent; covered in `07_model_based_rl/dataset_index/` (D4RL, RL Unplugged) and via cross-refs.”

**Now:** “**No dossier covers the core of this week.** Only robust and tube MPC are covered”; “RL Unplugged in the dataset indexes of `02_dqn_family/` and `03_policy_gradient_ac/`, and safety filters in”

**Evidence:** `references/dossiers/06_lqr_lqg/research_plan.md` puts H-infinity control out of scope. A text search finds RL Unplugged in dossiers 02 and 03 and not in dossier 07. Caught by comparing the table with the dossiers.

**Files:** `references/dossiers/mapping.md`

### C122 — The statement that all ledger entries are unverified was false for six of ten ledgers

**Was:** “All 19 entries are currently `Unverified`.”; “All 19 entries are currently `status: unverified` in the ledger.” (dossier 05). “All 19 entries currently `status: unverified`” (dossier 08). “All 13 entries currently carry `Status: Unverified`” (dossier 01). “All 23 entries are `status: unverified` in the ledger.” (dossier 03). Dossiers 02, 04, 06, 07, 09 and 10 had sentences of the same kind. “All 18 citations resolved as of 2026-05-17 against primary-source URLs” (dossier 10). “All dossier entries are currently `status: unverified` per the toolkit's” (mapping).

**Now:** “The current status of each entry is the `status:` field of `../bib_ledger.yml`.” (dossier 05; the other nine dossiers in the same sense). “A link that resolves does not show that it opens the right paper: compare title and first author (one Crossref request per DOI) before marking a row verified.” (dossier 10).

**Evidence:** The ledgers of dossiers 01 to 06 held 42 verified entries, two of them in dossier 05. For dossiers 07, 08 and 09 the sentence was still true, but it would have become false with the first verified entry. In dossier 10, two of the links that were counted as resolved opened other papers, and one DOI does not exist (C134). Caught by comparing the sentences with the ledgers.

**Files:** `references/dossiers/05_nonlinear_mpc/agent_index/README.md`, `references/dossiers/05_nonlinear_mpc/dossier/_dossier_readme.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/README.md`, `references/dossiers/10_adaptive_control/agent_index/README.md`, `references/dossiers/mapping.md`, `references/dossiers/01_tabular_dp/agent_index/README.md`, `references/dossiers/03_policy_gradient_ac/agent_index/README.md`, `references/dossiers/02_dqn_family/agent_index/README.md`, `references/dossiers/02_dqn_family/dossier/_dossier_readme.md`, `references/dossiers/03_policy_gradient_ac/dossier/_dossier_readme.md`, `references/dossiers/04_linear_mpc/agent_index/README.md`, `references/dossiers/04_linear_mpc/dossier/_dossier_readme.md`, `references/dossiers/06_lqr_lqg/agent_index/README.md`, `references/dossiers/06_lqr_lqg/dossier/_dossier_readme.md`, `references/dossiers/07_model_based_rl/agent_index/README.md`, `references/dossiers/07_model_based_rl/dossier/_dossier_readme.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/_dossier_readme.md`, `references/dossiers/09_decision_aware/agent_index/README.md`, `references/dossiers/09_decision_aware/dossier/_dossier_readme.md`, `references/dossiers/10_adaptive_control/dossier/_dossier_readme.md`

### C123 — Robust and tube MPC belong to Week 18

**Was:** “Week 16) tighten constraints to recover them, the gap MPC shares with LQR's Doyle warning”

**Now:** “Week 18) tighten constraints to recover them, the gap MPC shares with LQR's Doyle warning”

**Evidence:** Chapter 15 (`guides/web/src/content/chapters/ch15-mpc-fundamentals.mdx`) assigns both to Week 18, and so does `references/dossiers/mapping.md`. Caught by comparing the files that name a week.

**Files:** `references/evidence_matrix.md`

### C124 — mpc.pytorch has had no commit since 2024 and fails with control bounds on a current PyTorch

**Was:** “Fast differentiable MPC solver for PyTorch.”

**Now:** “No commit since 2024-08; the backward pass fails with control bounds on torch 2.12 (`mpc/util.py:35`).”

**Evidence:** Run with torch 2.12: `masked_fill_` receives a mask of type unsigned char and stops. With a boolean mask the gradients are right (error 4·10⁻¹³). Last commit 2024-08-27. The limitation is also recorded in dossier 08. Caught by running the code.

**Files:** `references/upstream_repos.md`

### C125 — PureJaxRL and Rejax need an old version of gymnax

**Was:** “1000x faster than PyTorch baselines on simple envs. Key reference for JAX RL patterns. |”; “Clean API, multiple algorithms. Good complement to PureJaxRL. |”

**Now:** “1000x faster than PyTorch baselines on simple envs (authors' figure). Key reference for JAX RL patterns. Last push 2024-09; needs `gymnax==0.0.9`, a default install crashes.”; “Good complement to PureJaxRL. Needs `gymnax==0.0.9`.”

**Evidence:** Run on 2026-12-23: the `step` function of gymnax 1.1.0 returns six values, which both programs do not expect. With gymnax 0.0.9 they work. Caught by running the code.

**Files:** `references/upstream_repos.md`

### C126 — MuJoCo Playground 1.x no longer uses JAX

**Was:** “Sim-to-real transfer tasks. Released 2025. |”

**Now:** “Version 1.x is PyTorch and MuJoCo Warp; the JAX environments are frozen at 0.2.0 (`rss2025` directory).”

**Evidence:** README of the repository: the JAX environments “are no longer uploaded to PyPI after `playground==0.2.0`”. Caught by reading the README.

**Files:** `references/upstream_repos.md`

### C127 — The H-infinity functions of python-control need an optional package

**Was:** “Python analog to MATLAB Control Toolbox. Essential for W11-W18 Python exercises. |”

**Now:** “`hinfsyn`, `h2syn` and `mixsyn` need the optional package slycot (binary wheels since 0.7.0, June 2026) and handle continuous time only.”

**Evidence:** python-control 0.10.2, run in the environment of this repository, which does not contain slycot. Package index: slycot 0.7.0 of 2026-06-16. Caught by running the functions.

**Files:** `references/upstream_repos.md`

### C128 — Isaac Lab does not need an RTX 3090, and legged_gym is superseded

**Was:** “Needs RTX 3090+.”; “RTX 3090 recommended.”

**Now:** “The default installation uses the Newton engine without Isaac Sim: a Turing or newer GPU with driver 595.58.03 or later on Linux x86_64 (documentation read 2026-12-24).”; “Superseded: its README says the environments have moved to Isaac Lab and that this repository gets limited updates.”

**Evidence:** Isaac Lab documentation, installation page; README of `leggedrobotics/legged_gym`. Both read on 2026-12-24. Caught by reading the documentation.

**Files:** `references/upstream_repos.md`

### C129 — Safety-Gymnasium is optional and does not install with the current stack

**Was:** “Required for W25 safe RL exercises.”

**Now:** “Optional for W25: it does not install with gymnasium 1.x or Python 3.11 and later.” The rows of OmniSafe (“Last release 0.5.0; last push 2025-03. Needs the pre-1.0 Gymnasium stack.”) and of the Safe-RL baselines (“No license file.”) now state their limits too.

**Evidence:** The package pins gymnasium 0.28.1 and mujoco 2.3.3; its README says “Python 3.11 is not supported for now”. The roadmap had it as optional for Week 25. Caught by trying the installation requirements against the locked versions.

**Files:** `references/upstream_repos.md`

### C130 — mbrl-lib and the DrQ-v2 repository are archived

**Was:** “Interchangeable models and planners. MIT license. |”; “DrQ-v2: data augmentation + DDPG for visual continuous control. Solves humanoid from pixels. |”

**Now:** “Interchangeable models and planners. MIT license. Archived; last push 2024-07.”; “Solves humanoid from pixels. Archived; last push 2022-05.”

**Evidence:** GitHub: archived on 2024-09-01 (mbrl-lib) and on 2023-10-31 (DrQ-v2). Caught by opening the repositories.

**Files:** `references/upstream_repos.md`

### C131 — The index has about 344 papers in 20 sections

**Was:** “(~135 papers, 18 sections: 15 core + 3 elective)” (`CLAUDE.md`). “~135 papers across 18 sections (15 core + 3 elective).” (index). “the broad literature *map* (~135 papers, 15+” (source hierarchy). “paper_index.md retains the full curation (~125 papers across 18 sections).” (mapping).

**Now:** “(~344 papers, 20 sections: 16 core, 3 elective, 1 proposed)” (`CLAUDE.md`). “~344 papers across 20 sections (16 core, 3 elective, 1 for a proposed elective).” (index). “the broad literature *map* (~344 papers, 20” (source hierarchy). “paper_index.md retains the full curation (~344 papers across 20 sections).” (mapping).

**Evidence:** Counted: 344 rows after the additions of this batch; 132 rows before it. The sections on robust control and on the choice of the next measurement are new. Caught by counting the rows.

**Files:** `CLAUDE.md`, `references/SOURCE_HIERARCHY.md`, `references/paper_index.md`, `references/dossiers/mapping.md`

### C132 — Paper index: identifiers, titles, authors, venues and years

Every arXiv identifier of the index was resolved, and title and authors were compared with the arXiv record; journal data come from Crossref unless stated otherwise. The first six rows had an identifier that opens another paper. For five papers the mark `[in-kb]` became `[needed]`, because the held paper was the other one: the DQN paper of 2015, Silver et al., Rusu et al., de Witt et al. and Zhao et al. The survey by Katayama et al. went from `[needed]` to `[in-kb]`.

| Was | Now | Evidence |
|---|---|---|
| “[1406.2199](https://arxiv.org/abs/1406.2199) \| Deterministic Policy Gradient Algorithms (Silver et al.)” | “Deterministic Policy Gradient Algorithms (ICML, [PMLR 32(1):387-395](https://proceedings.mlr.press/v32/silver14.html); no arXiv version)” | arXiv:1406.2199 is Simonyan and Zisserman, *Two-Stream Convolutional Networks for Action Recognition in Videos* |
| “[1804.02717](https://arxiv.org/abs/1804.02717) \| Sim-to-Real Transfer of Robotic Control with Dynamics Randomization (Peng et al.)” | “[1710.06537](https://arxiv.org/abs/1710.06537) \| Sim-to-Real Transfer of Robotic Control with Dynamics Randomization (Peng et al., ICRA 2018)” | arXiv:1804.02717 is DeepMimic, which now has a row of its own; see C102 |
| “[1710.06537](https://arxiv.org/abs/1710.06537) \| Sim-to-Real Robot Learning from Pixels with Progressive Nets (Rusu et al.)” | “[1610.04286](https://arxiv.org/abs/1610.04286) \| Sim-to-Real Robot Learning from Pixels with Progressive Nets (Rusu et al., CoRL 2017)” | arXiv:1710.06537 is the paper of the row above |
| “[2006.07869](https://arxiv.org/abs/2006.07869) \| Is Independent Learning All You Need in the StarCraft MARL Challenge? (de Witt et al.)” | “[2011.09533](https://arxiv.org/abs/2011.09533) \| Is Independent Learning All You Need in the StarCraft Multi-Agent Challenge? (Schroeder de Witt et al.)” | arXiv:2006.07869 is Papoudakis et al., *Benchmarking Multi-Agent Deep Reinforcement Learning Algorithms in Cooperative Tasks*, which now has a row of its own; it finds independent PPO below MAPPO on most tasks |
| “[2009.05228](https://arxiv.org/abs/2009.05228) \| Sim-to-Real Transfer in Deep RL for Robotics: a Survey (Zhao et al.)” | “[2009.13303](https://arxiv.org/abs/2009.13303) \| Sim-to-Real Transfer in Deep RL for Robotics: a Survey (Zhao et al., IEEE SSCI 2020)” | arXiv:2009.05228 is *Conditional Coupled Generative Adversarial Networks for Zero-Shot Domain Adaptation* |
| “[1312.5602](https://arxiv.org/abs/1312.5602) \| Human-Level Control Through Deep RL (Mnih et al., Nature 2015)” | “[1312.5602](https://arxiv.org/abs/1312.5602) \| Playing Atari with Deep RL (Mnih et al.)”; “Human-Level Control Through Deep RL (Nature 518:529-533, [doi](https://doi.org/10.1038/nature14236))” | Two papers; see C78 |
| “MPC-squared: Massively Parallel MPC (Wei et al.)” | “Motion Control of High-Dimensional Musculoskeletal Systems with Hierarchical Model-Based Planning (Wei et al., ICLR 2025)” | arXiv record 2505.08238; the row moved to the section on MPC and RL; see C41 |
| “Katayama & Ohtsuka 2023 \| Whole-Body Humanoid MPC (Advanced Robotics) \| Real-time whole-body MPC for humanoid locomotion with contact scheduling” | “Model Predictive Control of Legged and Humanoid Robots: Models and Algorithms (Katayama, Murooka & Tazaki, Advanced Robotics 37(5):298-315) \| Survey of the robot models and optimization algorithms used in MPC for legged and humanoid robots” | doi:10.1080/01691864.2023.2168134 |
| “Generalized LQR (Stanford)” | “Stochastic Control with Affine Dynamics and Extended Quadratic Costs (Barratt & Boyd, IEEE TAC 67(1):320-335)” | arXiv record 1811.00168; see C89 |
| “Safe RL + Constrained MDPs” | “A Survey of Safe Reinforcement Learning and Constrained MDPs: A Technical Survey on Single-Agent and Multi-Agent Safety (Kushwaha, Ravish, Lamba & Kumar)” | arXiv record 2505.17342 |
| “Safe RL Survey 2025: Lyapunov and Barrier Functions” | “A Review on Safe Reinforcement Learning Using Lyapunov and Barrier Functions (Kushwaha & Biron, Artificial Intelligence Review 59(11):229)” | arXiv record 2508.09128; doi:10.1007/s10462-026-11611-9; year 2026 |
| “A Review of Safe RL: Methods, Theory and Applications (Gu et al.)” | “A Review of Safe Reinforcement Learning: Methods, Theories, and Applications (Gu et al., IEEE TPAMI 46(12):11216-11235)” | doi:10.1109/TPAMI.2024.3457538 |
| “DDPG vs MPC for Adaptive Cruise Control (Lin et al.)” | “Comparison of Deep RL and MPC for Adaptive Cruise Control (Lin, McPhee & Azad, IEEE Transactions on Intelligent Vehicles 6(2):221-231)” | arXiv record 1910.12047; year 2021 instead of 2019 |
| “MPC-MDP Formal Equivalence (IEEE TAC 69(2):1149-1156)” | “Equivalence of Optimality Criteria for Markov Decision Process and Model Predictive Control (Kordabad, Zanon & Gros, IEEE TAC 69(2):1149-1156)” | arXiv record 2210.04302 |
| “V-JEPA: Video Joint Embedding Predictive Architecture (Bardes et al.)” | “Revisiting Feature Prediction for Learning Visual Representations from Video (V-JEPA; Bardes et al., TMLR)” | arXiv record 2404.08471 |
| “Actor-Critic MPC (Romero et al.)” | “Actor-Critic Model Predictive Control: Differentiable Optimization Meets RL for Agile Flight (Romero et al., IEEE T-RO 42:673-692)” | doi:10.1109/tro.2025.3644945; year 2026 instead of 2023 |
| “BP-MPC: Optimizing Closed-Loop Performance Using BackPropagation (Zuliani et al.)” | “BP-MPC: Optimizing the Closed-Loop Performance of MPC Using BackPropagation (Zuliani et al., IEEE TAC 70(9):5690-5704)” | doi:10.1109/tac.2025.3545767; year 2025 instead of 2023 |
| “GPU Differentiable MPC \| GPU-accelerated differentiable MPC solver; enables batch optimization at scale” | “Differentiable Model Predictive Control on the GPU (Adabag et al., ICLR 2026) \| GPU-accelerated differentiable MPC solver for batches of problems; no inequality constraints” | arXiv:2510.06179, full text |
| “Cost-Matching MPC for Humanoids” | “Cost-Matching Model Predictive Control for Efficient RL in Humanoid Locomotion” | arXiv record 2603.28243; see C88 |
| “Control-Oriented RL: A Survey (Wiley)” | “Control Oriented Reinforcement Learning: A Survey of Recent Progress and Applications (International Journal of Robust and Nonlinear Control 36(2):694-718” | doi:10.1002/rnc.70152; the paper was not read |
| “(m,b)-VAML: Calibrated Value-Aware Model Learning (ICML)” | “Calibrated Value-Aware Model Learning with Probabilistic Environment Models ((m,b)-VAML, ICML)” | arXiv record 2505.22772 |
| “RL vs MPC on Power Oscillation Damping (IEEE Trans SMC-B 39(2):517-529)” | “Reinforcement Learning Versus Model Predictive Control: A Comparison on a Power System Problem (IEEE Transactions on Systems, Man, and Cybernetics, Part B 39(2):517-529, [doi](https://doi.org/10.1109/TSMCB.2008.2007630))” | Crossref; the paper compares both methods on the damping of power oscillations |
| “PixelBrax: Learning Control from Pixels End-to-End on GPU (2025)” | “PixelBrax: Learning Continuous Control from Pixels End-to-End on the GPU” | arXiv record 2502.00021 |
| “HPIPM: A High-Performance QP Solver Framework for MPC” | “HPIPM: A High-Performance Quadratic Programming Framework for MPC” | arXiv record 2003.02547 |
| “Survey of Model-Based RL (Luo et al.)” | “A Survey on Model-Based RL (Luo et al., Science China Information Sciences 67(2):121101)” | arXiv record 2206.09328 |
| “Synthesis of MPC and RL (Reiter et al.)” | “Synthesis of MPC and RL: Survey and Classification (Reiter et al., Annual Reviews in Control 61:101045” | doi:10.1016/j.arcontrol.2026.101045; year 2026 instead of 2025 |
| “Dual Adaptive MPC Using Exact Set-Membership Reformulation (IFAC)” | “Dual Adaptive MPC Using an Exact Set-Membership Reformulation (IFAC-PapersOnLine 56(2):8457-8463)” | arXiv record 2211.16300 |
| “Feedback and Optimal Sensitivity (IEEE TAC)” | “Feedback and Optimal Sensitivity: Model Reference Transformations, Multiplicative Seminorms, and Approximate Inverses (IEEE TAC 26(2):301-320)” | Crossref |
| “State-Space Solutions to Standard H2 and H-infinity Control Problems (IEEE TAC)” | “State-Space Solutions to Standard H2 and H-infinity Control Problems (IEEE TAC 34(8):831-847)” | Crossref |
| “Dyna, an Integrated Architecture for Learning, Planning, and Reacting (Machine Learning)” | “Dyna, an Integrated Architecture for Learning, Planning, and Reacting (ACM SIGART Bulletin 2(4):160-163)” | doi:10.1145/122344.122377 |
| “Actor-Critic Algorithms (NIPS 2000)” | “Actor-Critic Algorithms (NIPS 1999, Advances 12)” | Conference of 1999; the volume of proceedings appeared in 2000 |
| “Verschueren et al. 2021 \| acados: Modular Open-Source Framework for Fast Embedded Optimal Control (Mathematical Programming Computation)” | “Verschueren et al. 2022 \| acados: Modular Open-Source Framework for Fast Embedded Optimal Control (Mathematical Programming Computation 14(1):147-183)” | Online in October 2021, in print in 2022 |
| “Dual Control Theory (Avtomatika i Telemekhanika) \| Dual effect: optimal control must balance exploitation (control) and exploration (identification) \| 1961” | “Dual Control Theory, four parts (Avtomatika i Telemekhanika) \| Dual effect: optimal control must balance exploitation (control) and exploration (identification) \| 1960” | The parts appeared in 1960 and 1961; the year column holds the first |
| “Mastering Diverse Domains Through World Models (Hafner et al.)” | “Mastering Diverse Domains Through World Models (Hafner et al.; in Nature as "Mastering diverse control tasks through world models", 640:647-653, 2025)” | doi:10.1038/s41586-025-08744-2 |
| “Deep RL for Robotics: A Survey of Real-World Successes (Tang et al.)” | “Deep RL for Robotics: A Survey of Real-World Successes (Tang et al., Annual Review of Control, Robotics, and Autonomous Systems 8:153-188)” | Crossref |
| “RL for Safety-Critical Control Under Model Uncertainty Using CLF and CBF (Choi et al.)” | “RL for Safety-Critical Control Under Model Uncertainty Using CLF and CBF (Choi, Castañeda, Tomlin & Sreenath, RSS)” | arXiv record 2004.07584 |
| “Wang 2024 \| Physics-Informed RL for Optimal Control of Nonlinear Systems (AIChE Journal)” | “Wang & Wu 2024 \| Physics-Informed RL for Optimal Control of Nonlinear Systems (AIChE Journal 70(10):e18542) \| Policy iteration with physics-informed networks for the value function and the policy, for unknown dynamics with input constraints; conditions for closed-loop stability; chemical process example” | doi:10.1002/aic.18542, abstract and conclusion |

**Files:** `references/paper_index.md`

### C133 — Essay: venues, years and authors

Compared with the records of the publisher, of Crossref and of arXiv. Wrong author names that belong to a claim are in C39 and C48.

| Was | Now | Evidence |
|---|---|---|
| “Mamba (Gu & Dao, *ICLR 2024*)” | “Mamba (Gu & Dao, *COLM 2024*, arXiv:2312.00752)” | The list of accepted papers of COLM 2024 contains it; the proceedings of ICLR 2024 do not |
| “(Katayama & Ohtsuka, *Advanced Robotics*, 2023)” | Removed together with the sentence that cited it (C26) | The paper is a survey by Katayama, Murooka and Tazaki, doi:10.1080/01691864.2023.2168134 |
| “(LeCun, Chopra & Hadsell, NIPS 2006 tutorial)” | “(LeCun, Chopra, Hadsell, Ranzato & Huang, "A Tutorial on Energy-Based Learning," in *Predicting Structured Data*, MIT Press, 2007)” | Front matter of the text, http://yann.lecun.com/exdb/publis/pdf/lecun-06.pdf |
| “(arXiv:2502.02133, to appear in *Annual Reviews in Control*, 2026)” | “(Reiter et al., *Annual Reviews in Control* 61:101045, 2026; arXiv:2502.02133)” | doi:10.1016/j.arcontrol.2026.101045 |
| “*Mathematical Programming Computation*, 2021) achieves” | “*Mathematical Programming Computation*, 14(1):147–183, 2022) combines” | doi:10.1007/s12532-021-00208-8; online in October 2021, in print in 2022 |
| “arXiv:2312.15521, 2023) treat MPC as a differentiable policy” | “BP-MPC (Zuliani, Balta and Lygeros, *IEEE TAC* 70(9):5690–5704, 2025)” | doi:10.1109/tac.2025.3545767; see C62 |
| “(arXiv:2312.06211, 2023) formally establish that "structured state-space models are deep Wiener models"” | “(*SYSID 2024*, arXiv:2312.06211) show that a stack of SSM layers with constant matrices” | IFAC-PapersOnLine 58(15):247–252, doi:10.1016/j.ifacol.2024.08.536 |

**Files:** `notes/rl_mpc_synthesis.md`

### C134 — Dossier 10 (adaptive control): links that opened other papers

Each link was opened, or its DOI was resolved through Crossref, and title and authors were compared.

| Was | Now | Evidence |
|---|---|---|
| “https://doi.org/10.1109/TAC.1985.1104032”; “doi:10.1109/TAC.1985.1104032” | “https://doi.org/10.1109/TAC.1985.1104070”; “doi:10.1109/TAC.1985.1104070” | The old DOI is Conte and Perdon, *On the causal factorization problem*, IEEE TAC 30(8):811–813. Rohrs et al. is IEEE TAC 30(9):881–889 |
| “doi:10.1016/0005-1098%2873%2990062-8” | “doi:10.1016/0005-1098(73)90073-3” | The old DOI does not exist. Åström and Wittenmark (1973) is Automatica 9(2):185–199 |
| “https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=at&paperid=11617”; “https://en.wikipedia.org/wiki/Dual_control_theory”; “- **Dual Control Theory, I** — Fel'dbaum” | “https://www.mathnet.ru/eng/at12624”; “https://www.mathnet.ru/eng/at12665” | The old Math-Net page is V. V. Naumchenko, *On reliability of ideally reserved systems* (1964). The new pages are Parts I and II of Feldbaum's *Dual Control Theory*, 21(9):1240–1249 and 21(11):1453–1464 |

**Files:** `references/dossiers/10_adaptive_control/agent_index/03_robustness_modifications.md`, `references/dossiers/10_adaptive_control/agent_index/05_dual_control_and_bridges.md`, `references/dossiers/10_adaptive_control/bib_ledger.yml`, `references/dossiers/10_adaptive_control/dossier/02_self_tuning_regulators.md`, `references/dossiers/10_adaptive_control/dossier/03_robustness_modifications.md`

### C135 — Dossier 05 (nonlinear MPC): links, years and one venue

Each link was opened, or its DOI was resolved through Crossref, and title and authors were compared.

| Was | Now | Evidence |
|---|---|---|
| “https://www.sciencedirect.com/science/article/abs/pii/S0959152402000176” | “https://doi.org/10.1016/S0959-1524%2801%2900023-3” | The old address does not belong to Diehl et al. (2002), Journal of Process Control 12(4):577–585 |
| “https://www.sciencedirect.com/science/article/abs/pii/S0967066117300011” | “https://doi.org/10.1016/j.conengprac.2016.12.009” | The old address is a paper on magnetic levitation in the same volume. The do-mpc paper is Lucia et al. (2017), Control Engineering Practice 60:51–62 |
| “bibkey: koenemann2017openocl”; “title: 'OpenOCL — the open optimal control library'”; “IROS 2017 Workshop on Model Predictive Control”; “(IROS 2017 MPC Workshop)”; “authors: Koenemann, Licitra, Alp & Diehl (2017)”; “https://www.syscop.de/research/software/open-optimal-control-library” | “bibkey: koenemann2019openocl”; “Robotics Science and Systems 2019, workshop submission (extended abstract)”; “https://openocl.github.io/publications/” | The project's own list of publications names the workshop of June 2019. No trace of a paper of 2017 was found. The repository is archived, last push 2020-05-24 |
| “http://www.nobhillpublishing.com/mpc-paperback/index-mpc.html” | “https://sites.engineering.ucsb.edu/~jbraw/mpc/” | The old page answers with error 404 (book by Rawlings, Mayne and Diehl) |
| “Zanelli, Domahidi, Jerez & Morari (2017)” | “Zanelli, Domahidi, Jerez & Morari (2020; online 2017)” | International Journal of Control 93(1):13–29, doi:10.1080/00207179.2017.1316017 |

**Files:** `references/dossiers/05_nonlinear_mpc/agent_index/02_real_time_and_embedded.md`, `references/dossiers/05_nonlinear_mpc/agent_index/03_modeling_frameworks.md`, `references/dossiers/05_nonlinear_mpc/agent_index/04_stability_and_pedagogy.md`, `references/dossiers/05_nonlinear_mpc/bib_ledger.yml`, `references/dossiers/05_nonlinear_mpc/dossier/03_modeling_frameworks.md`

### C136 — Dossier 08 (hybrids of MPC and RL): venues, versions and code

Compared with Crossref, arXiv and the repositories. Several rows replace a remark that something was not yet verified.

| Was | Now | Evidence |
|---|---|---|
| “MPCritic: A plug-and-play MPC architecture for reinforcement learning \| Lawrence, Banker & Mesbah (2025) \| AAMAS 2025” | “MPCritic: A plug-and-play MPC architecture for reinforcement learning \| Lawrence, Banker & Mesbah (2025) \| IEEE CDC 2025, 1048-1054” | doi:10.1109/cdc57313.2025.11312516; the ledger of the same dossier already had CDC 2025 |
| “(originally arXiv 2018, CDC 2018 conference version)”; “arXiv 2018, CDC 2018 conference version).” | “(first version arXiv:1812.05506v1, 2018)”; “paper, "Linear Model Predictive Safety Certification for Learning-Based Control" (7130-7135), is a different paper.” | The CDC paper of Wabersich and Zeilinger has the doi:10.1109/CDC.2018.8619829 and another title |
| “IEEE TAC acceptance not confirmed on arXiv landing”; “2025 acceptance not confirmed on arXiv landing)”; “(unverified body claim) IEEE TAC 2025 publication of arXiv:2312.15521.” | “IEEE Transactions on Automatic Control 70(9), 5690-5704 (2025), doi:10.1109/tac.2025.3545767”; “code_url: https://github.com/RiccardoZuliani98/bpmpc” | Crossref; the repository belongs to the first author of BP-MPC |
| “"Best Paper Finalist" claim is on author pages but”; “Finalist" claim is on author pages but not on arXiv comments” | “best paper finalist (conference announcement of 2021-11-08)” | Announcement of the Conference on Robot Learning 2021, for LOOP |
| “arXiv preprint (to appear, Annual Reviews in Control 2026)”; “it was an arXiv preprint at compile time and the final” | “Annual Reviews in Control 61, 101045 (2026), doi:10.1016/j.arcontrol.2026.101045; arXiv 2025” | Crossref; the published version was read |
| “(Specific algorithm classes — Q-learning vs policy gradient — discussed in §IV of paper; abstract refers generically to RL as a function approximator. (unverified body claim.))” | “by Q-learning or policy gradient,” | arXiv:1904.04152 uses both |
| (no quotation, because other rows still use the words: the code lines of Gros and Zanon and of BP-MPC said that no widely known repository exists) | “no author code; a community re-implementation of the paper's linear example is in https://github.com/FilippoAiraldi/mpc-reinforcement-learning”; “- **Code:** https://github.com/RiccardoZuliani98/bpmpc” | The two repositories |

**Files:** `references/dossiers/08_mpc_rl_hybrids/agent_index/01_rl_tuned_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/02_td_mpc_family.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/04_safe_rl_via_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/README.md`, `references/dossiers/08_mpc_rl_hybrids/bib_ledger.yml`, `references/dossiers/08_mpc_rl_hybrids/dossier/01_rl_tuned_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/04_safe_rl_via_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/05_theory_bridges.md`

### C137 — Dossier 04 (linear MPC): an author and a title

Crossref record of doi:10.1109/TAC.2005.843854, IEEE TAC 50(3):406–410. The wrong name stood in four places.

| Was | Now | Evidence |
|---|---|---|
| “Rakovic, Kerrigan, Kouvaritakis & Mayne” | “Rakovic, Kerrigan, Kouramas & Mayne” | The third author is K. I. Kouramas |
| “Invariant approximations of the minimal robustly positively invariant set” | “Invariant approximations of the minimal robust positively invariant set” | Title of the paper |

**Files:** `references/dossiers/04_linear_mpc/agent_index/04_robust_and_tube_mpc.md`, `references/dossiers/04_linear_mpc/agent_index/README.md`, `references/dossiers/04_linear_mpc/bib_ledger.yml`, `references/dossiers/04_linear_mpc/dossier/04_robust_and_tube_mpc.md`

### C138 — Dossier 01 (tabular dynamic programming): a conference title on a journal article

Compared with the Crossref record of the journal article.

| Was | Now | Evidence |
|---|---|---|
| “- **On the Sample Complexity of Reinforcement Learning with a Generative Model** — Azar”; “title: 'On the Sample Complexity of Reinforcement Learning with a Generative Model'”; “On the Sample Complexity of Reinforcement Learning with a Generative Model \| Azar”; “primary_url: https://arxiv.org/abs/1206.6461”; “- **Source:** https://arxiv.org/abs/1206.6461” | “Minimax PAC bounds on the sample complexity of reinforcement learning with a generative model”; “https://doi.org/10.1007/s10994-013-5368-1” | The title and the link were those of the ICML 2012 paper, arXiv:1206.6461; volume and pages were those of the article in Machine Learning 91(3):325–349 (2013) |

**Files:** `references/dossiers/01_tabular_dp/agent_index/03_complexity_and_sample_bounds.md`, `references/dossiers/01_tabular_dp/bib_ledger.yml`, `references/dossiers/01_tabular_dp/dossier/03_complexity_and_sample_bounds.md`

### C139 — List of repositories: the venue of JaxMARL

Compared with the proceedings page.

| Was | Now | Evidence |
|---|---|---|
| “Multi-agent RL in JAX (ICLR 2025).” | “Multi-agent RL in JAX (NeurIPS 2024, Datasets and Benchmarks).” | Proceedings of NeurIPS 2024; an extended abstract appeared at AAMAS 2024, and no ICLR version was found |

**Files:** `references/upstream_repos.md`

### C140 — List of courses: editions and instructors

Compared with the course pages.

| Was | Now | Evidence |
|---|---|---|
| “Full semester, YouTube (Winter 2019) + assignments” | “Full semester, latest edition Winter 2026; assignments with starter code” | Page of Stanford CS 234 |
| “\| **Instructor** \| Zachary Manchester \|” | “\| **Instructor** \| Zachary Manchester (Spring 2025); Christopher Atkeson (Spring 2026, https://www.cs.cmu.edu/~cga/dynopt/) \|” | Pages of the 2025 and 2026 editions of CMU 16-745 |

**Files:** `references/courses.md`

### C141 — `make graph-export` does not run

**Was:** The list of targets gave the command without a condition.

**Now:** “`make graph-export` does not run at present, because research-kb no longer has the command that it calls. Until it has one, run `make graph-refresh` after the index changes.”

**Evidence:** Run on 2026-12-24: research-kb answers “No such command 'graph'”. Caught by running the target.

**Files:** `scripts/README.md`, `scripts/build_graph_export.py`, `Makefile`

### C142 — Actor-critic: what the theorem of 2000 covers

**Was:** “two-timescale actor-critic converges with a linear critic (`konda2000actor`)”

**Now:** “For the average cost of a finite MDP, actor-critic with a linear TD(1) critic whose features contain the components of $\nabla_\theta\log\pi_\theta(a\mid s)$, and with an actor slower than the critic, satisfies $\liminf_k \lVert\nabla J(\theta_k)\rVert = 0$ with probability one”

**Evidence:** Konda and Tsitsiklis, “Actor-Critic Algorithms”, NIPS 1999 proceedings, Theorem 2. For a TD(α) critic with α < 1, Theorem 3 gives only a small gradient norm, and only for α close enough to 1. Caught by the audit of Chapter 8.

**Files:** `references/evidence_matrix.md`, `references/paper_index.md`, `references/dossiers/03_policy_gradient_ac/agent_index/01_foundations.md`, `references/dossiers/03_policy_gradient_ac/dossier/01_foundations.md`

### C143 — PPO: which implementation details were tested

**Was:** “much of PPO's edge is code-level detail — advantage normalization, value clipping, learning-rate annealing, orthogonal init (`engstrom2020implementation`)”

**Now:** “most of PPO's gain over TRPO comes from code-level details, of which value-function clipping, reward scaling, orthogonal initialization and learning-rate annealing were tested in all 16 on/off combinations (`engstrom2020implementation`)”

**Evidence:** Engstrom et al. (2020), arXiv:2005.12729, Section 3 and Figure 1. The paper lists nine optimizations and ablates the first four. Advantage normalization is not among the nine. Caught by the audit of Chapter 8.

**Files:** `references/evidence_matrix.md`, `references/paper_index.md`, `references/dossiers/03_policy_gradient_ac/agent_index/04_benchmarking_and_reproducibility.md`, `references/dossiers/03_policy_gradient_ac/dossier/04_benchmarking_and_reproducibility.md`

### C144 — Dossier 01 (tabular dynamic programming): what the older papers prove

Compared with the full texts or, where the row says so, with the abstracts.

| Was | Now | Evidence |
|---|---|---|
| “Develops DP as fixed-point iteration of monotone contraction operators on a Banach space.” | “Graduate text on modelling and finite-horizon DP, deterministic and stochastic, with an introduction to infinite-horizon problems.” | Publisher's page of Bertsekas, *Dynamic Programming and Optimal Control*, http://www.athenasc.com/dpbook.html. The analysis with contraction mappings is in Vol. II |
| “time that grows only with log of the effective horizon, not horizon itself”; “`tseng1990horizon` gives the precise log-horizon result” | “whose time is proportional to log(1/ε), log(H) and 1/(1-γ)” | Tseng (1990), doi:10.1016/0167-6377(90)90022-W, abstract. H is the number of stages; the time is linear in the effective horizon 1/(1−γ) |
| “Proves that asynchronous updates concentrated on relevant states still converge to optimal”; “converges on the relevant reachable set without enumerating all states” | “converges on the relevant reachable states without updating all the others, if the starting values are optimistic” | Barto, Bradtke and Singh (1995), theorem on trial-based RTDP: stochastic shortest-path problems with positive costs, a policy that reaches the goal from every state, and starting costs that do not overestimate the optimal ones |
| “need one more ingredient — **monotonicity**” | “updates converge for the same reason in any order, as long as no state is starved: a contraction in the sup norm brings each state closer to $v_*$ on its own” | Bertsekas, Vol. II (4th edition, 2012), section 2.6 |
| “order-of-magnitude fewer updates on large MDPs.”; “Establishes that ordering DP updates by Bellman-residual magnitude can yield order-of-magnitude reductions in updates needed to converge on large MDPs.” | “On maze tasks it often finds optimal solutions 5 to 10 times faster (Sutton & Barto 2018, Example 8.4).” | Moore and Atkeson (1993), abstract, compare observations and real time. The priority of a predecessor is the size of the change times the transition probability, not its Bellman residual |
| “extends the result to broader operator classes including modified PI” | “Tightens the worst-case iteration count of two variants of policy iteration on discounted MDPs, Howard's PI and Simplex-PI.” | Scherrer (2013), arXiv:1306.0386, abstract; the word “modified” does not occur in the text |
| “shows hardness for some non-discounted variants”; “Investigates the decidability and complexity of approximate VI” | “Shows that this problem is EXP-complete, which settles a question open since Papadimitriou and Tsitsiklis (1987).” | Balaji et al. (2018), arXiv:1807.04920, abstract |
| “Each env exposes its transition kernel `P` as a Python dict” | “FrozenLake, Taxi and CliffWalking expose their transition kernel `P` as a Python dict, so value and policy iteration need no sampling; Blackjack does not” | Source of Gymnasium: `self.P` occurs in three of the four files |

**Files:** `references/dossiers/01_tabular_dp/agent_index/01_foundations_and_canon.md`, `references/dossiers/01_tabular_dp/agent_index/02_async_and_prioritized.md`, `references/dossiers/01_tabular_dp/agent_index/03_complexity_and_sample_bounds.md`, `references/dossiers/01_tabular_dp/dataset_index/01_environment_suites.md`, `references/dossiers/01_tabular_dp/dossier/00_synthesis.md`, `references/dossiers/01_tabular_dp/dossier/02_async_and_prioritized.md`, `references/dossiers/01_tabular_dp/dossier/03_complexity_and_sample_bounds.md`, `references/evidence_matrix.md`

### C145 — Dossiers 02 and 03 (DQN family, policy gradients): what single papers show

Compared with the full texts, with the source code or with the changelog, as the rows say.

| Was | Now | Evidence |
|---|---|---|
| “§ B1 (D4RL Atari)”; “ALE shows up in D4RL's subset”; “Less widely used than D4RL but more comprehensive for Atari.” | “D4RL (§ B1) has no Atari data.”; “D4RL has no Atari data.” | README of the D4RL repository: mazes, MuJoCo locomotion, Adroit, kitchen, Flow and CARLA |
| “outperforming epsilon-greedy on hard-exploration Atari games.”; “Improves performance on hard-exploration Atari games (Montezuma's Revenge, Venture) where epsilon-greedy stalls.” | “on Venture the scores fall (DQN 319 to 97, Dueling 1433 to 815), and on Montezuma's Revenge every agent stays below 60 (human 4753).” | Fortunato et al. (2018), arXiv:1706.10295, Table 3 |
| “Establishes the sticky-actions convention used in Rainbow and subsequent work.”; “updates best-practice evaluation protocols used by Rainbow and subsequent work.” | “Introduces the sticky-actions convention for later evaluations (Rainbow used no-op starts and human starts, not sticky actions).” | arXiv:1710.02298 (the word “sticky” does not occur) and arXiv:1812.06110, Table 1 |
| “State-of-the-art on Atari-57 at the time.”; “Achieves state-of-the-art Atari performance” | “nearly matches Rainbow on Atari-57 (median 218% of the human score against 230% with no-op starts; 162% against 153% with human starts)” | Dabney et al. (2018), arXiv:1806.06923, section 1 and Table 1 |
| “Outperforms vanilla DQN on 46 of 57 Atari games.”; “competitive or better than DQN on 46 of 57 Atari games.” | “scores higher than the single-stream Double DQN on 46 of 57 Atari games.” | Wang et al. (2016), arXiv:1511.06581, section 4.2 |
| “with importance sampling weighted by \|TD error\|^α.” | “by sampling with probability proportional to \|TD error\|^α.” | Schaul et al. (2016), arXiv:1511.05952: the importance-sampling weights correct the bias of this sampling |
| “Adds reward clipping (-1/0/+1) and frame-skipping.” | “Keeps the reward clipping (-1/0/+1) and the frame skipping of the 2013 paper and adds the separate target network” | Mnih et al. (2013), arXiv:1312.5602, section 5; see C78 |
| “~57 Atari 2600 games” | “hundreds of Atari 2600 games, of which 57 are the usual benchmark set” | Bellemare et al. (2013), arXiv:1207.4708, abstract |
| “Chapter 9 covers value-function approximation theory and the deadly triad's failure modes.” | “Chapter 11 covers off-policy methods and the deadly triad.” | Sutton and Barto (2018), section 11.3 |
| “First practical deep-RL PG method with monotonic-improvement guarantees;”; “trades TRPO's monotonicity for a”; “trades TRPO's theoretical monotonicity for a” | “Proves monotonic improvement for an idealized procedure; the practical algorithm approximates it and has no such guarantee” | Schulman et al. (2015), arXiv:1502.05477, abstract |
| “first off-policy max-entropy method demonstrated on real-robot deployment.”; “demonstrates real-robot deployment for the first time in an off-policy max-entropy framework.” | “trains on real robots, as soft Q-learning (arXiv:1803.06773) had done before.” | arXiv:1803.06773 is from March 2018, the longer SAC paper arXiv:1812.05905 from December 2018 |
| “with thousands of parallel environment workers” | “with up to 64 parallel workers in the reported comparison (Figure 1)” | Heess et al. (2017), arXiv:1707.02286 |
| “A3C trained Atari and TORCS faster on 16 CPU cores than DQN on a GPU.” | “on TORCS only the asynchronous methods were compared.” | Mnih et al. (2016), arXiv:1602.01783, Figure 1, section 5.2 and Figure S6 |
| “Konda & Tsitsiklis 2000 gave the first convergence proof.” | “Konda & Borkar (SIAM J. Control Optim. 38(1), 94-123, 1999) proved convergence for lookup-table policies” | Konda and Tsitsiklis (NIPS 1999), Introduction |
| “Unifies several prior actor-critics (original Actor-Critic, LSTD-Q learning)”; “Unifies several prior actor-critics (LSTD-Q, original Actor-Critic)” | “Shows that the original Actor-Critic and Bradtke's Linear Quadratic Q-Learning are natural actor-critic algorithms” | Peters and Schaal (2008), doi:10.1016/j.neucom.2007.11.026, abstract |
| “(take the minimum of two independently learned critics)” | “(take the minimum of two critics, which share the replay buffer and the target)” | Fujimoto et al. (2018), arXiv:1802.09477, section 4.2 and Algorithm 1 |
| “~30 continuous-control tasks across ~10 domains”; “benchmark used by SAC, TD3, Dreamer, TD-MPC, and most modern continuous-control papers.” | “28 benchmarking tasks in 14 domains”; “the SAC and TD3 papers used OpenAI Gym tasks.” | Source of dm_control, counted; arXiv:1801.01290 and arXiv:1802.09477 |
| “Apache-2.0 since DeepMind 2021 open-source release.”; “Open-sourced under Apache-2.0 by DeepMind in 2021.”; “DeepMind (open-sourced 2021).” | “Apache-2.0; open source since May 2022 (version 2.2.0).” | Changelog of MuJoCo, version 2.2.0 (23 May 2022): “now fully open-source software” |

**Files:** `references/dossiers/02_dqn_family/agent_index/01_origin_and_corrections.md`, `references/dossiers/02_dqn_family/agent_index/02_distributional_exploration_integration.md`, `references/dossiers/02_dqn_family/agent_index/03_benchmarks_scaling_pedagogy.md`, `references/dossiers/02_dqn_family/agent_index/README.md`, `references/dossiers/02_dqn_family/dataset_index/02_offline_datasets.md`, `references/dossiers/02_dqn_family/dataset_index/README.md`, `references/dossiers/02_dqn_family/dossier/01_origin_and_corrections.md`, `references/dossiers/02_dqn_family/dossier/02_distributional_exploration_integration.md`, `references/dossiers/02_dqn_family/dossier/03_benchmarks_scaling_pedagogy.md`, `references/dossiers/03_policy_gradient_ac/agent_index/01_foundations.md`, `references/dossiers/03_policy_gradient_ac/agent_index/02_trust_region_and_on_policy.md`, `references/dossiers/03_policy_gradient_ac/agent_index/03_off_policy_continuous_action.md`, `references/dossiers/03_policy_gradient_ac/agent_index/04_benchmarking_and_reproducibility.md`, `references/dossiers/03_policy_gradient_ac/agent_index/README.md`, `references/dossiers/03_policy_gradient_ac/dataset_index/01_simulators_and_datasets.md`, `references/dossiers/03_policy_gradient_ac/dataset_index/README.md`, `references/dossiers/03_policy_gradient_ac/dataset_ledger.yml`, `references/dossiers/03_policy_gradient_ac/dossier/01_foundations.md`, `references/dossiers/03_policy_gradient_ac/dossier/02_trust_region_and_on_policy.md`, `references/dossiers/03_policy_gradient_ac/dossier/03_off_policy_continuous_action.md`, `references/dossiers/03_policy_gradient_ac/dossier/04_benchmarking_and_reproducibility.md`, `references/dossiers/07_model_based_rl/dataset_index/01_substrates.md`, `references/dossiers/07_model_based_rl/dataset_ledger.yml`, `references/dossiers/08_mpc_rl_hybrids/dataset_index/01_substrates.md`, `references/dossiers/08_mpc_rl_hybrids/dataset_ledger.yml`, `references/dossiers/09_decision_aware/dataset_index/01_substrates.md`

### C146 — Dossiers 04 and 05 (MPC): stability, economic MPC and solvers

Compared with the full texts or with the source code of the solvers.

| Was | Now | Evidence |
|---|---|---|
| “Establishes the "four ingredients" recipe (terminal cost + terminal set + local control law + monotone value function).”; “Defines the canonical "four ingredients" recipe”; “the four ingredients survey” | “Names three ingredients (terminal cost, terminal constraint set, local controller) and gives four conditions on them, A1-A4, that are sufficient for closed-loop stability.” | Mayne, Rawlings, Rao and Scokaert (2000), doi:10.1016/S0005-1098(99)00214-9, sections 2.5, 3.10 and 6.1 |
| “Establishes the average-performance guarantee that justifies economic MPC over a steady-state setpoint controller in dissipative systems.” | “is never worse than the cost of that steady state; no dissipativity is needed. If the system is dissipative, the steady state is already optimal on average.” | Angeli, Amrit and Rawlings (2012), doi:10.1109/TAC.2011.2179349, Theorem 1 needs only a feasible start |
| “stability requires dissipativity rather than the classical positive-definite stage cost.” | “the standard stability proof assumes strict dissipativity in place of a positive-definite stage cost.” | The same paper: dissipativity is a sufficient condition |
| “valid for both terminal-constraint and terminal-cost formulations.” | “stated with a terminal equality constraint, for finite and infinite horizons” | Diehl, Amrit and Rawlings (2011). arXiv:1911.03210, section 1, assigns the terminal cost to Amrit, Rawlings and Angeli (2011) |
| “Establishes the "symbolic model -> code-generated embedded solver" paradigm for NMPC.”; “Establishes the code-generation-from-symbolic-model paradigm for NMPC” | “Code generation for NMPC was introduced earlier, by Ohtsuka's AutoGenU (2004).” | Houska, Ferreau and Diehl, *Automatica* 47(10):2279–2285, 2011, doi:10.1016/j.automatica.2011.08.020, Introduction. That paper, not the one on the ACADO Toolkit, describes the export of a complete solver |
| “with HSL / MA27 / MUMPS sparse linear solvers.” | “with the sparse linear solver MA27 (Harwell library).” | Wächter and Biegler, preprint 2004/03/836 of Optimization Online: 954 problems of the CUTEr set, solved with MA27 |
| “IPOPT / qpOASES / acados as solver backends.”; “First Python-native MPC library targeting reproducibility” | “built on CasADi for symbolic modeling, with IPOPT as the solver (BONMIN for mixed-integer problems).”; “to an MPC toolbox.” | Source of do-mpc 5.1.2: no file contains “acados” or “qpoases”. The abstract of doi:10.1016/j.conengprac.2023.105676 claims no priority |
| “OSQP is dense general-purpose ADMM with arbitrary problem shape;” | “OSQP is a general-purpose ADMM solver for sparse convex QPs of any structure;” | Stellato et al. (2020), arXiv:1711.08013: “based on sparse linear algebra” |
| “using vertex enumeration over the polyhedral parameter regions.” | “the Karush-Kuhn-Tucker conditions at one parameter give the polyhedral region with the same active constraints” | Borrelli, *Constrained Optimal Control of Linear and Hybrid Systems* (2003), chapter 1, on the paper of Bemporad et al. |
| “~120 convex QP problems of varying dimension” | “138 convex QP problems of varying dimension” | README of the repository maros_meszaros_qpbenchmark |
| “Each ships nominal system matrices + uncertainty bounds + canonical control task definition.”; “Each ships nominal system + uncertainty bounds”; “Controlgym is the first attempt at standardization.” | “Each ships nominal system matrices and a control task definition.”; “Each ships a nominal system.”; “the systems come from the earlier COMPleib collection (Leibfritz, 2004).” | Zhang et al. (2023), arXiv:2311.18736, sections 1 and 2.1 |

**Files:** `references/dossiers/04_linear_mpc/agent_index/01_foundations_and_theory.md`, `references/dossiers/04_linear_mpc/agent_index/03_software_and_benchmarks.md`, `references/dossiers/04_linear_mpc/agent_index/README.md`, `references/dossiers/04_linear_mpc/dataset_index/01_solver_benchmarks.md`, `references/dossiers/04_linear_mpc/dataset_ledger.yml`, `references/dossiers/04_linear_mpc/dossier/03_software_and_benchmarks.md`, `references/dossiers/05_nonlinear_mpc/agent_index/01_formulation_and_solvers.md`, `references/dossiers/05_nonlinear_mpc/agent_index/02_real_time_and_embedded.md`, `references/dossiers/05_nonlinear_mpc/agent_index/04_stability_and_pedagogy.md`, `references/dossiers/05_nonlinear_mpc/agent_index/README.md`, `references/dossiers/05_nonlinear_mpc/dossier/02_real_time_and_embedded.md`, `references/dossiers/05_nonlinear_mpc/dossier/04_stability_and_pedagogy.md`, `references/dossiers/10_adaptive_control/dataset_index/01_benchmark_suite.md`

### C147 — Dossier 06 (LQR): what is proved about learning a regulator

Compared with the full texts or, where the row says so, with the abstracts.

| Was | Now | Evidence |
|---|---|---|
| “First end-to-end finite-sample suboptimality bound for learning LQR from a single trajectory”; “"What's the first sample-complexity bound for learning LQR?"” | “from N independent rollouts of which the analysis uses one data point each. Fiechter (COLT 1997) had shown that discounted LQR is PAC-learnable” | Dean et al. (2020), arXiv:1710.01688, sections 1 and 2 and related work |
| “, matching the known-system lower bound up to log factors.”; “achieves a fast rate matching the (known-system) lower bound” | “the cost gap is quadratic in the model error, against linear for the robust design of Dean et al., which tolerates larger model errors.” | Mania, Tu and Recht (2019), arXiv:1902.07826: the last section names the optimal rate as an open question |
| “≤ c‖∇J(K)‖² near stabilizing K” | “≤ c‖∇J(K)‖² for every stabilizing K, if the covariance of the initial state has full rank” | Fazel et al. (2018), arXiv:1801.05039, Lemma 3 and Corollary 5 |
| “rich enough to expose every essential difficulty of learning-to-control (exploration, model error, non-convex landscape).” | “Exploration is easier than in general reinforcement learning, because the dynamics can be learned from anywhere in the state space (Dean et al.).” | Dean et al. (2020), arXiv:1710.01688 |
| “Establishes LQR as the canonical closed-form DP solution for linear-Gaussian dynamics with quadratic cost”; “Establishes LQR via the variational HJB / DP approach” | “Gives a complete theory of the regulator problem for deterministic linear systems with quadratic cost, through the Hamilton-Jacobi equation” | Kalman (1960), *Boletín de la Sociedad Matemática Mexicana*, section 1, sets the paper apart from his earlier work with dynamic programming |
| “Establishes the formal duality between optimal stochastic estimation and deterministic optimal control through twin Riccati equations”; “Establishes the duality between optimal stochastic estimation and deterministic optimal control through twin Riccati equations.” | “Uses the duality between estimation and deterministic control, already shown in the 1960 paper, to prove the continuous-time results.” | Kalman (1960), doi:10.1115/1.3662552, abstract: the filtering problem “is shown to be the dual of the noise-free regulator problem” |

**Files:** `references/dossiers/06_lqr_lqg/agent_index/01_foundations_classical_lqr_lqg.md`, `references/dossiers/06_lqr_lqg/agent_index/03_lqr_rl_benchmark.md`, `references/dossiers/06_lqr_lqg/agent_index/README.md`, `references/dossiers/06_lqr_lqg/dossier/01_foundations_classical_lqr_lqg.md`, `references/dossiers/06_lqr_lqg/dossier/03_lqr_rl_benchmark.md`

### C148 — Dossier 07 (model-based RL): results, benchmarks and licenses

Compared with the full texts, with the README files or with the license files.

| Was | Now | Evidence |
|---|---|---|
| “with one-tenth the wall-clock training time of comparable model-free methods.” | “Training takes about 3 hours per 10⁶ steps on one GPU (PlaNet: 11 hours); D4PG needs 24 hours to reach similar performance.” | Hafner et al. (2020), arXiv:1912.01603, paragraph on the implementation |
| “100,000 environment steps per game = ~2 hours of real-time play.”; “on Atari at 100k frames.”; “(~100k environment frames, equivalent to about 2 hours of human play)”; “with only 100K interaction frames (approximately 2 hours of gameplay)” | “100,000 agent steps (400,000 frames) per game, about 2 hours of play.” | Kaiser et al. (2020), arXiv:1903.00374: “100K agent steps (400K frames)” |
| “(SimPLe, DreamerV2, EfficientZero, DrQ, SPR)”; “used in SimPLe / EfficientZero / DreamerV2 for” | “(SimPLe, EfficientZero, DrQ, SPR)”; “DreamerV2 is evaluated at 200M environment steps.” | Hafner et al. (2021), arXiv:2010.02193, Table 1 |
| “"What's the SOTA Atari 100k method?"”; “as the SOTA low-data Atari recipe.” | “Later methods with higher mean scores: BBF (arXiv:2305.19452) and EfficientZero V2 (arXiv:2403.00564).” | arXiv:2403.00564, Table 1: mean scores 1.945, 2.247 and 2.428 times the human score |
| “across 150+ domains”; “span 150+ domains.” | “on more than 150 tasks;”; “for more than 150 tasks.” | Hafner et al. (2023), arXiv:2301.04104, abstract: “over 150 diverse tasks” |
| “Latent-dynamics CEM-MPC with a TD-learned terminal value function.” | “Latent-dynamics MPC, planned by MPPI with CEM-style top-k elites” | Hansen et al. (2022), arXiv:2203.04955 |
| “propagates uncertainty via particle-based rollouts rather than analytic moment matching;”; “Scales the PILCO posture to higher-dimensional state spaces and larger trial counts” | “fits a Gaussian to them and samples new particles from it (moment matching, which the paper calls crucial);”; “results are reported for the cart-pole swing-up only.” | Gal, McAllister and Rasmussen (2016), *Improving PILCO with Bayesian neural network dynamics models*, section III |
| “Proves the P-MDP lower-bounds the true MDP return for every policy” | “Proves that the return in the P-MDP is approximately a lower bound of the return in the real environment, for every policy” | Kidambi et al. (2020), arXiv:2005.05951, abstract |
| “into a model-free PPO/TRPO learner” | “into a model-free TRPO learner” | Kurutach et al. (2018), arXiv:1802.10592, title |
| “MBPO: bounds model-induced error via short branched rollouts”; “monotonic-improvement guarantees under model error” | “MBPO: short branched rollouts, supported by measured model error; taken literally, its first bound is best without model rollouts (k = 0).”; “bounds on policy improvement under model error” | Janner et al. (2019), arXiv:1906.08253v3, p. 4; see C8 |
| “Visual offline RL datasets across 4 DM Control domains (cheetah-run, walker-walk, humanoid-walk, finger-spin), 4 suboptimality levels” | “Visual offline RL datasets for 3 DM Control tasks (walker-walk, cheetah-run, humanoid-walk), 5 levels each” | Lu et al. (2022), arXiv:2206.04779, section 4.1 |
| “ML10 / MT10 (10-task), ML45 / MT45 (45-train + 5-test) variants.” | “ML10 and ML45 (10 or 45 training tasks and 5 test tasks), MT10 and MT50 (multi-task, 10 or 50 tasks).” | README of Meta-World |
| “NetHack General Public License (NGPL) + custom additions.”; “MIT (code); dataset license unknown.”; “CC-BY-4.0 (datasets) + MIT (code).” | “Apache-2.0.”; “MIT (code) + CC-BY-4.0 (dataset, LICENSE_DATASET file).”; “MIT (code); no license stated for the datasets.” | License files of the repositories of MiniHack, RoboNet and V-D4RL, in this order |

**Files:** `references/dossiers/07_model_based_rl/agent_index/01_classical_dyna_and_dynamics_learning.md`, `references/dossiers/07_model_based_rl/agent_index/02_latent_world_models.md`, `references/dossiers/07_model_based_rl/agent_index/03_sample_efficient_atari_image_control.md`, `references/dossiers/07_model_based_rl/agent_index/04_theory_and_offline_mbrl.md`, `references/dossiers/07_model_based_rl/agent_index/README.md`, `references/dossiers/07_model_based_rl/dataset_index/01_substrates.md`, `references/dossiers/07_model_based_rl/dataset_index/README.md`, `references/dossiers/07_model_based_rl/dossier/02_latent_world_models.md`, `references/dossiers/07_model_based_rl/dossier/03_sample_efficient_atari_image_control.md`, `references/dossiers/07_model_based_rl/dossier/04_theory_and_offline_mbrl.md`, `references/dossiers/07_model_based_rl/research_plan.md`, `references/dossiers/09_decision_aware/agent_index/04_muzero_family.md`

### C149 — Dossiers 08 and 09 (hybrids of MPC and RL, decision-aware models): classes and losses

Compared with the full texts, except where the row names an abstract.

| Was | Now | Evidence |
|---|---|---|
| “with a proposed classification into (1) RL inside MPC (tune cost/model/constraints), (2) MPC inside RL (planning as policy), and (3) RL parallel to MPC (safety filter, policy mixing).” | “(1) MPC as an expert actor, (2) MPC within the deployed policy”; “(3) MPC as part of the critic.” | Reiter et al. (2026), arXiv:2502.02133, text before section VII |
| “Methods that use a (robust) MPC as a safety projection layer for an RL policy” | “In Zanon & Gros a robust MPC is itself the policy, and RL (Q-learning) tunes its parameters.” | Zanon and Gros, arXiv:1906.04005; Wabersich and Zeilinger, arXiv:1812.05506 |
| “projects an RL policy's action onto the closest action with a recursively feasible safe terminal set.” | “if no plan is found, the problem is solved again with a shorter horizon, and in the end the terminal safety controller takes over.” | Wabersich and Zeilinger (2021), arXiv:1812.05506, Algorithm 1 |
| “safety set, providing closed-loop constraint guarantees while RL handles exploration / performance.” | “the constraint guarantees hold only while the uncertainty set contains every real transition.” | Zanon and Gros (2021), arXiv:1906.04005v2, equation (11) and Theorem 2 |
| “reports 20-30% improvement over baseline actor-critic methods on standard benchmarks per paper body.” | “is −64.74 (SD 13.87), against −135.85 (SD 147.38) for a deep RL agent, with at most 3 state-constraint violations against 49.”; “https://github.com/tbanker/MPCritic” | Banker, Lawrence and Mesbah (2025), arXiv:2504.01086v2, Table II |
| “**Model-based RL without MPC at inference** (Dyna, PETS, MBPO, Dreamer)” | “PETS runs MPC with the cross-entropy method at every step and is kept there because its contribution is the probabilistic ensemble model.” | Chua et al. (2018), arXiv:1805.12114, Algorithm 1 |
| “(Tennessee Eastman, Otter mixing reactor)”; “(Tennessee Eastman, do-mpc examples)”; “Reference implementation for Gros-Zanon-style economic MPC; RL-tunable MPC backbone.” | “(an evaporation process, a continuously stirred tank reactor)”; “the module `do_mpc.differentiator` gives the derivatives of the solution with respect to its parameters.” | arXiv:1904.04152, 1906.04005 and 2210.04302 contain neither process and do not name do-mpc |
| “The VAML lineage — value-weighted transition-model losses”; “weights the loss by the value-function *gradient* rather than the value function itself”; “that weights prediction errors by their effect on the Bellman backup of a chosen value-function class” | “The VAML lineage — transition-model losses that measure the error (P̂ − P)V” | Farahmand, Barreto and Nikovski (AISTATS 2017); Farahmand (NeurIPS 2018), equation (11); Voelcker et al., arXiv:2204.01464v2; see C45 |
| “Defines value-aware loss — the founding decision-aware loss”; “Defines VAML — the founding decision-aware loss” | “Defines the first value-aware loss of this line (Joseph et al., ICRA 2013”; “had already chosen models by the return they give” | Joseph et al., ICRA 2013, pp. 939–946, doi:10.1109/icra.2013.6630686 |
| “Explains the theoretical legitimacy of MuZero's latent model being arbitrarily different from the true environment.”; “can diverge arbitrarily from the true environment dynamics yet still produce optimal-quality plans.” | “still give the same Bellman updates for the chosen policies and functions; the larger this set, the fewer such models remain.” | Grimm et al. (2020), arXiv:2011.03506, abstract |
| “yield bounded planning regret, justifying their use in practical algorithms like MuZero and IterVAML.” | “Bounds the performance of approximately value-equivalent models for arbitrary sets of functions” | Grimm et al. (NeurIPS 2022), full text: MuZero does not occur, and IterVAML occurs only in the related work |
| “First demonstration that an end-to-end value-prediction architecture” | “Outperforms model-free and model-based baselines in a stochastic environment where an accurate observation model is hard to learn, and DQN on several Atari games.” | Oh, Singh and Lee (2017), arXiv:1707.03497, abstract |
| “index the substrates evaluated by MuZero / EfficientZero / VAML / VaGraM / TreeQN —” | “VaGraM used Gym tasks, which are not catalogued here” | Voelcker et al. (2022), arXiv:2204.01464 |

**Files:** `references/dossiers/08_mpc_rl_hybrids/agent_index/01_rl_tuned_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/05_theory_bridges.md`, `references/dossiers/08_mpc_rl_hybrids/agent_index/README.md`, `references/dossiers/08_mpc_rl_hybrids/dataset_index/01_substrates.md`, `references/dossiers/08_mpc_rl_hybrids/dataset_index/README.md`, `references/dossiers/08_mpc_rl_hybrids/dataset_ledger.yml`, `references/dossiers/08_mpc_rl_hybrids/dossier/04_safe_rl_via_mpc.md`, `references/dossiers/08_mpc_rl_hybrids/dossier/05_theory_bridges.md`, `references/dossiers/08_mpc_rl_hybrids/research_plan.md`, `references/dossiers/09_decision_aware/agent_index/01_abstract_planning_architectures.md`, `references/dossiers/09_decision_aware/agent_index/02_value_aware_loss_functions.md`, `references/dossiers/09_decision_aware/agent_index/03_value_equivalence_theory.md`, `references/dossiers/09_decision_aware/agent_index/README.md`, `references/dossiers/09_decision_aware/dataset_index/README.md`, `references/dossiers/09_decision_aware/dossier/01_abstract_planning_architectures.md`, `references/dossiers/09_decision_aware/dossier/02_value_aware_loss_functions.md`, `references/dossiers/09_decision_aware/dossier/03_value_equivalence_theory.md`

### C150 — Dossier 10 (adaptive control): Anderson's review and the self-tuning regulator

Compared with the full text (Anderson) and with abstracts (the other papers).

| Was | Now | Evidence |
|---|---|---|
| “paired with the specific modifications (Parks Lyapunov redesign, σ-modification, projection, dead-zones, multiple-model schemes) that resolved each failure mode.”; “retrospectively diagnoses the entire arc.”; “retrospectively diagnoses the full failure modes.” | “Reviews five cases in which theory and practice did not agree: the MIT rule, bursting, the Rohrs counterexample, iterative identification and controller redesign, and multiple-model adaptive control.” | Anderson (2005), *Communications in Information and Systems* 5(1), section titles |
| “Defines the STR and the certainty-equivalence principle that anchors indirect adaptive control;”; “combined with minimum-variance or pole-placement control using” | “It applies certainty equivalence, a principle known since Simon (1956) and Theil (1957)”; “combined with minimum-variance control using” | Simon, *Econometrica* 24(1):74, 1956; Theil, *Econometrica* 25(2):346, 1957; abstract of Åström and Wittenmark (1973) |
| “original dual-control papers establishing the probing-vs-caution tradeoff”; “Origin of the dual-control framing — probing-vs-caution tradeoff” | “Origin of the dual-control problem: the input must both regulate the plant and probe it” | Abstracts of both parts on Math-Net (at12624, at12665). The split into caution and probing is of 1976; see C6 |

**Files:** `references/dossiers/10_adaptive_control/agent_index/02_self_tuning_regulators.md`, `references/dossiers/10_adaptive_control/agent_index/03_robustness_modifications.md`, `references/dossiers/10_adaptive_control/agent_index/README.md`, `references/dossiers/10_adaptive_control/dossier/03_robustness_modifications.md`, `references/dossiers/10_adaptive_control/research_plan.md`

### C151 — Evidence matrix: conditions that were missing

Found by the audit of the chapters that the worksheets cite, `audits/2026-12-24_math_audit_ch01-15.md`.

| Was | Now | Evidence |
|---|---|---|
| “is accuracy- and structure-dependent: the companion (`async_dp.py`) shows it wins to a *target* accuracy” | “but each update also re-evaluates the backup at all predecessors, and counted in evaluations it is slower on most of these grids.” | Count of backup evaluations in the companion of Chapter 1 |
| “decouples action selection from evaluation to cut the max-overestimation bias”; “Double DQN corrects most of it.” | “selects the action with the online network and evaluates it with the target network, which reduces the max-overestimation bias”; “Double DQN reduces the bias, by less the more its two networks agree.” | Van Hasselt, Guez and Silver (2016), arXiv:1509.06461: the target network is “not fully decoupled” from the online network |
| “the triad forfeits the contraction (ch05).”; “from replay (decorrelation + reuse + re-weighting)” | “with off-policy data the averaged update of a bootstrapping method can be unstable (ch05).”; “at the price of more off-policy data” | Sutton and Barto (2018), sections 11.2 and 11.3 |
| “baselines and the GAE $\lambda$ dial trade bias for variance.” | “A state-dependent baseline changes only the variance; the $\lambda$ of GAE trades variance against the bias of the critic.” | Schulman et al. (2016), arXiv:1506.02438; the missing factor γᵗ: Nota and Thomas (2020), arXiv:1906.07073 |
| “No convergence guarantee under function approximation (the deadly triad).” | “No convergence guarantee covers the deep methods as they are run, and the off-policy ones combine function approximation, bootstrapping and off-policy data, the deadly triad.” | TD(λ) with linear features and on-policy data does converge: Tsitsiklis and Van Roy (1997), doi:10.1109/9.580874 |
| “are the existence/uniqueness conditions for the stabilizing solution.”; “the ARE solution is unique under stabilizability + detectability,” | “the equation has exactly one positive-semidefinite solution, and it stabilizes.”; “the positive-semidefinite ARE solution is unique under stabilizability + detectability,” | The equation has other solutions that are not positive semidefinite; a scalar equation has two roots |

**Files:** `references/evidence_matrix.md`

### C152 — Essay: smaller statements about single papers and events

Compared with the full texts or with the dated source that the row names.

| Was | Now | Evidence |
|---|---|---|
| “produced emergent meta-learning behavior — the robot solved the cube even while wearing a rubber glove or having fingers tied together.” | “In tests that the authors did not quantify, it still performed several face rotations and cube flips with a rubber glove on the hand or with some fingers tied together.” | Akkaya et al. (2019), arXiv:1910.07113, section 8.4 |
| “automatically fell back to proprioception when cameras failed.” | “fell back to proprioception when the terrain map from LiDAR or depth cameras was missing, incomplete or misleading.” | Miki et al. (2022), arXiv:2201.08117, abstract |
| “replaced an entire multi-layer control engineering pipeline for 19 magnetic coils with a single RL controller” | “replaced, after the usual controller had formed the plasma, the nested control architecture for 19 magnetic coils with a single RL controller” | Degrave et al. (2022), doi:10.1038/s41586-021-04301-9, main text |
| “It undermines the MPC community's assumption that model accuracy is essential, and it undermines the RL community's argument that model-free methods are needed when models are poor.” | “This result qualifies an assumption on each side: that MPC always needs an accurate model, and that a poor model leaves only model-free methods.” | The result is an existence theorem; see C1 and C3 |
| “which derives **optimal** A matrices for linear dynamical systems that track polynomial projections of input history.” | “which derives the state matrix A with which a linear dynamical system tracks the **optimal** polynomial approximation of its input history.” | Gu et al. (2020), arXiv:2008.07669: the approximation is optimal, not the matrix; see C5 |
| “built on this with three equivalent views: continuous-time ODE, discrete recurrence, and convolution” | “a continuous-time differential equation, the recurrence obtained from it by a bilinear discretization, and the convolution of the input with the impulse response of that recurrence.” | Gu et al. (2022), arXiv:2111.00396, text before equation (3): the discretization is an approximation, so only the recurrence and the convolution are equal |
| “The Open X-Embodiment collaboration aggregated ~1M demonstration trials across many robots” | “about 580,000 of them are grasp attempts that robots collected for the RL system QT-Opt, not human demonstrations.” | arXiv:2310.08864; the count of the QT-Opt set (580,392) is from TensorFlow Datasets |
| “and his stochastic optimal control framework (Todorov, 2002) can support both interpretations.” | “was published as "a physics engine for model-based control" (Todorov, Erez and Tassa, *IROS* 2012) and became a common simulator for RL benchmarks.” | Title of the paper of 2012. The paper of 2002 is about human movement: Todorov and Jordan, *Nature Neuroscience* 5(11):1226–1235 |
| “that implicitly favors MPC-style planning in abstract representation spaces.” | “"is essentially what is known as Model-Predictive Control (MPC) with receding horizon in the optimal control literature,"” | LeCun (2022), *A Path Towards Autonomous Machine Intelligence*, section 3.1.2: the paper says so itself |
| “which he championed as "the dark matter of intelligence," became the dominant training paradigm — a spectacularly correct prediction.” | “The phrase "the dark matter of intelligence" is from a blog post of March 2021 and is not a forecast.” | Date of the blog post. In language processing the method was already usual after 2019 (arXiv:2108.07258, section 1.1) |
| “was correct for 2014–2021 but GANs were subsequently displaced by diffusion models.” | “In 2016 LeCun called adversarial training (GANs) "the most interesting idea in the last 10 years in ML, in my opinion" (Quora session, 28 July 2016).”; “In image synthesis, diffusion models overtook GANs in 2021” | The remark is a judgement of 2016 on the ten years before, not a prediction. Dhariwal and Nichol (2021), arXiv:2105.05233, abstract |

**Files:** `notes/rl_mpc_synthesis.md`

### C153 — Paper index: what four papers show

Compared with the full texts, except the first row, which was compared with the abstract.

| Was | Now | Evidence |
|---|---|---|
| “Retrospective on 20 years of MPC theory; identifies open problems” | “Recalls a few past achievements of MPC, gives an overview of developments current in 2014 and suggests directions for research” | Mayne (2014), doi:10.1016/j.automatica.2014.10.128, abstract |
| “near-perfect success on precision-assembly and dual-arm tasks in 1-2.5 h of training” | “in 1-2.5 h of training on nearly all of them (6 h for the timing belt)” | Luo et al. (2024), arXiv:2410.21845, p. 15 and Table 1a |
| “KL-regularized control yields linearly-solvable MDPs; optimal policy in closed form via desirability” | “If the controller chooses the distribution of the next state itself and pays a KL divergence for it, the undiscounted problem becomes linear under an exponential transform” | Todorov, *Linearly-solvable Markov decision problems*, NIPS 2006. With a discount or with random transitions that the controller cannot choose, the equation is not linear; the audit of Chapter 9 found the same error there |
| “RL competitive with MPC for power system stabilization; model-free advantage” | “with a good model, both give essentially equivalent policies” | Ernst et al. (2009), p. 526; see C38 |

**Files:** `references/paper_index.md`
