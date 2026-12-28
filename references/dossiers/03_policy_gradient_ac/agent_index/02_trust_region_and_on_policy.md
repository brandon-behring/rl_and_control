# Trust-Region, Clipping & On-Policy Actor-Critic

TRPO, PPO, GAE, and the synchronous/asynchronous deep actor-critic
architectures (A3C, A2C, ACKTR, IMPALA, PPG). The modern on-policy paradigm.

## B1. Trust-region & clipped surrogate objectives

- **TRPO (Trust Region Policy Optimization)** — Schulman, Levine, Moritz, Jordan & Abbeel (ICML 2015).
  - **Source:** https://arxiv.org/abs/1502.05477
  - **Code:** — (no widely-known canonical repo distinct from rllab/baselines)
  - **Mechanism:** Maximizes the importance-sampled surrogate objective `E_{s,a∼π_old}[(π_new(a|s)/π_old(a|s)) · A^π_old(s,a)]` subject to `E[KL(π_old ‖ π_new)] ≤ δ`. Solves the constrained subproblem via a conjugate-gradient computation of the Fisher-matrix-vector product followed by a line search.
  - **Result:** Proves monotonic improvement for an idealized procedure; the practical algorithm approximates it and has no such guarantee, but "tends to give monotonic improvement" in the experiments; the surrogate-objective + KL-trust-region template is inherited by PPO and its successors.
  - **Status:** Verified.

- **PPO (Proximal Policy Optimization)** — Schulman, Wolski, Dhariwal, Radford & Klimov (arXiv 2017).
  - **Source:** https://arxiv.org/abs/1707.06347
  - **Code:** — (no widely-known canonical repo distinct from OpenAI baselines)
  - **Mechanism:** Replaces TRPO's hard KL constraint with a clipped probability-ratio surrogate `L^CLIP(θ) = E[min(r_t(θ) Â_t, clip(r_t(θ), 1−ε, 1+ε) Â_t)]`, allowing multiple SGD epochs over each rollout batch with first-order optimizers.
  - **Result:** Defines the clipped-surrogate PPO objective; gives up TRPO's explicit KL constraint for a substantially simpler implementation that has become the de-facto on-policy deep-RL baseline.
  - **Status:** Verified.

- **Truly Proximal Policy Optimization** — Wang, He, Wen & Tan (UAI 2019, PMLR vol. 115).
  - **Source:** https://arxiv.org/abs/1903.07940
  - **Code:** https://github.com/wangyuhuix/TrulyPPO
  - **Mechanism:** Argues PPO's clipping does not strictly bound the probability ratio in practice; introduces TR-PPO-RB (Trust-Region-PPO with Rollback) using a trust-region-based clipping trigger and a rollback clipping function.
  - **Result:** Shows that PPO can drift outside its intended trust region empirically; the proposed rollback clipping more faithfully enforces the trust-region property, with reported improvements in stability and sample efficiency on MuJoCo.
  - **Status:** Unverified.

## B2. Variance reduction via advantage estimation

- **GAE (Generalized Advantage Estimation)** — Schulman, Moritz, Levine, Jordan & Abbeel (ICLR 2016).
  - **Source:** https://arxiv.org/abs/1506.02438
  - **Code:** — (no widely-known canonical repo distinct from rllab)
  - **Mechanism:** Estimates the advantage `Â^GAE(λ)_t = Σ_{k≥0}(γλ)^k δ_{t+k}` where δ_t is the one-step TD residual; λ ∈ [0,1] interpolates between the high-bias-low-variance one-step TD estimate (λ=0) and the low-bias-high-variance Monte-Carlo return (λ=1). Both policy and value function are optimized under trust-region constraints.
  - **Result:** Establishes GAE-λ as the standard variance-reduction technique for deep PG; enables stable learning on 3D-locomotion tasks with neural-network policies and value functions of >10,000 parameters.
  - **Status:** Verified.

## B3. Synchronous & asynchronous deep actor-critic

- **A3C (Asynchronous Advantage Actor-Critic)** — Mnih, Badia, Mirza, Graves, Lillicrap, Harley, Silver & Kavukcuoglu (ICML 2016).
  - **Source:** https://arxiv.org/abs/1602.01783
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Multiple actor-learner threads on a single multi-core CPU each interact with their own environment copy and asynchronously update shared parameters via Hogwild-style writes; the actor-critic variant uses an n-step advantage as the policy-gradient signal.
  - **Result:** Defines A3C; the synchronous variant A2C came later. On five Atari games the asynchronous methods on 16 CPU cores learned faster than DQN on a GPU; on TORCS only the asynchronous methods were compared.
  - **Status:** Unverified.

- **ACKTR (Actor Critic using Kronecker-Factored Trust Region)** — Wu, Mansimov, Grosse, Liao & Ba (NeurIPS 2017).
  - **Source:** https://arxiv.org/abs/1708.05144
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Approximates the actor's Fisher information matrix and the critic's Gauss-Newton matrix via K-FAC (Kronecker-Factored Approximate Curvature), enabling natural-gradient updates for both with computational cost only 10-25% above SGD-based methods.
  - **Result:** First scalable natural-gradient actor-critic for deep RL; reports 2-3× sample-efficiency improvement over A2C/TRPO across Atari and MuJoCo benchmarks.
  - **Status:** Unverified.

- **IMPALA (Importance Weighted Actor-Learner Architectures)** — Espeholt, Soyer, Munos, Simonyan, Mnih, Ward, Doron, Firoiu, Harley, Dunning, Legg & Kavukcuoglu (ICML 2018).
  - **Source:** https://arxiv.org/abs/1802.01561
  - **Code:** — (no widely-known canonical repo)
  - **Mechanism:** Decouples acting and learning: many distributed actors generate trajectories using a lagged copy of the policy and stream them to a centralized learner that applies the V-trace off-policy correction to account for the policy lag.
  - **Result:** Defines V-trace and the actor-learner architecture; demonstrates scaling to thousands of machines and supports multi-task learning across DMLab-30 and Atari-57 in a single architecture with reported throughput around 250,000 frames/sec.
  - **Status:** Unverified.

- **PPG (Phasic Policy Gradient)** — Cobbe, Hilton, Klimov & Schulman (ICML 2021).
  - **Source:** https://arxiv.org/abs/2009.04416
  - **Code:** https://github.com/openai/phasic-policy-gradient
  - **Mechanism:** Alternates between standard PPO updates (policy + value loss on separate heads) and a periodic auxiliary "distillation" phase that trains the policy network to match the value function's features, decoupling policy and value-function objectives.
  - **Result:** Improves sample efficiency over PPO on the Procgen benchmark by sharing features across policy and value functions without the interference of joint optimization on a shared trunk.
  - **Status:** Unverified.
