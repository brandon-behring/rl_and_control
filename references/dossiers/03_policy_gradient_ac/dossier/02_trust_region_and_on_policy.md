# Policy Gradient & Actor-Critic — Trust-Region, Clipping & On-Policy Actor-Critic

The modern on-policy paradigm. Trust-region methods (TRPO, PPO, Truly-PPO)
constrain per-update policy change to stabilize deep PG training.
Advantage-estimation tricks (GAE) and synchronous/asynchronous actor-critic
architectures (A3C / A2C / ACKTR / IMPALA / PPG) are the workhorse
implementations on which the rest of on-policy deep RL builds.

## B1. Trust-region & clipped surrogate objectives

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Trust Region Policy Optimization | Schulman, Levine, Moritz, Jordan & Abbeel (2015) | ICML 2015 | arXiv:1502.05477 | — | Performs a constrained policy update that maximizes a surrogate objective subject to a KL-divergence bound between the new and old policy, computed via Fisher-matrix-vector products. | Proves monotonic improvement for an idealized procedure; the practical algorithm approximates it and has no such guarantee; introduces the surrogate-objective + KL-trust-region template that PPO and successors inherit. |
| Proximal Policy Optimization Algorithms | Schulman, Wolski, Dhariwal, Radford & Klimov (2017) | arXiv preprint | arXiv:1707.06347 | — | Replaces TRPO's hard KL constraint with a clipped probability-ratio surrogate objective, allowing simple first-order SGD optimization with multiple epochs per rollout batch. | Defines the clipped-surrogate PPO objective; gives up TRPO's explicit KL constraint for a substantially simpler implementation that has become the de-facto on-policy deep-RL baseline. |
| Truly Proximal Policy Optimization | Wang, He & Tan (2020) | UAI 2019 (PMLR vol. 115) | arXiv:1903.07940 | — | Argues that PPO's clipping does not strictly enforce a trust region and proposes Trust-Region-PPO-Rollback (TR-PPO-RB), which uses a trust-region-based trigger and a rollback clipping function. | Demonstrates that PPO can drift outside its intended trust region in practice and provides a clipping rule that more faithfully enforces the trust-region property, with improved stability and sample efficiency on MuJoCo. |

## B2. Variance reduction via advantage estimation

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| High-Dimensional Continuous Control Using Generalized Advantage Estimation | Schulman, Moritz, Levine, Jordan & Abbeel (2016) | ICLR 2016 | arXiv:1506.02438 | — | Introduces a λ-weighted exponentially-discounted sum of TD residuals as a low-variance, low-bias advantage estimator analogous to TD(λ), combined with trust-region optimization for both the policy and the value function. | Establishes Generalized Advantage Estimation (GAE-λ) as the standard variance-reduction technique for deep policy-gradient methods; enables stable learning on high-dimensional locomotion with neural-network policies and value functions. |

## B3. Synchronous & asynchronous deep actor-critic

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| Asynchronous Methods for Deep Reinforcement Learning | Mnih, Badia, Mirza, Graves, Lillicrap, Harley, Silver & Kavukcuoglu (2016) | ICML 2016 | arXiv:1602.01783 | — | Runs multiple parallel actor-learners on a single multi-core CPU, each interacting with its own environment copy and asynchronously updating shared parameters; the A3C variant uses an actor-critic loss. | Establishes A3C as a stable, CPU-friendly deep-RL training paradigm; the synchronous variant A2C (introduced in follow-up community work) becomes the standard reference on-policy actor-critic baseline. |
| Scalable Trust-Region Method for Deep Reinforcement Learning using Kronecker-Factored Approximation | Wu, Mansimov, Liao, Grosse & Ba (2017) | NeurIPS 2017 | arXiv:1708.05144 | — | Applies Kronecker-Factored Approximate Curvature (K-FAC) to estimate the Fisher information matrix efficiently, enabling natural-gradient updates for both the actor and the critic in trust-region style. | Introduces ACKTR — the first scalable natural-gradient actor-critic for deep RL; reports 2-3× sample-efficiency improvement over A2C/TRPO on Atari and MuJoCo at modest per-step overhead. |
| IMPALA: Scalable Distributed Deep-RL with Importance Weighted Actor-Learner Architectures | Espeholt, Soyer, Munos, Simonyan, Mnih, Ward, Doron, Firoiu, Harley, Dunning, Legg & Kavukcuoglu (2018) | ICML 2018 | arXiv:1802.01561 | — | Decouples acting and learning across thousands of machines, using V-trace off-policy correction to reconcile the lag between actor-generated trajectories and the centralized learner's current policy. | Defines V-trace and the actor-learner architecture; demonstrates that this combination scales to thousands of machines and supports multi-task learning across DMLab-30 and Atari-57 in a single architecture. |
| Phasic Policy Gradient | Cobbe, Hilton, Klimov & Schulman (2020) | ICML 2021 | arXiv:2009.04416 | openai/phasic-policy-gradient | Alternates between standard PPO updates and a feature-distillation phase that distills value-function features back into the policy network, decoupling policy and value-function objectives. | Introduces PPG — separates policy-optimization phases from value-distillation phases to avoid the shared-vs-separate-network tradeoff; reports improved sample efficiency on the Procgen benchmark relative to PPO. |
