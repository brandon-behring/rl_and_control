# The DP unification thesis: a critical second opinion

**The claim that reinforcement learning and model predictive control share a common ancestor in dynamic programming is mathematically correct but operationally misleading.** Bertsekas's elegant Newton's method interpretation of one-step lookahead holds rigorously only for LQR; its extension to general nonlinear systems rests on abstract DP machinery that no independent group has verified. Meanwhile, the empirical record since 2020 reveals a more nuanced landscape than either camp acknowledges: RL has achieved superhuman performance in domains where MPC is computationally intractable, while the Gros–Zanon result proves that MPC with a *wrong* model can still deliver optimal policies — demolishing the "you need a good world model" assumption from the MPC side itself. This report stress-tests the core thesis across ten dimensions, examining what each community gets right, what it gets wrong, and where the field's genuine blind spots lie.

---

## 1. Bertsekas's Newton's method interpretation is elegant but narrowly proven

Bertsekas's 2024 IFAC paper ("Model Predictive Control and Reinforcement Learning: A Unified Framework Based on Dynamic Programming," *IFAC-PapersOnLine*, Vol. 58, No. 18, pp. 363–383, presented at NMPC 2024 in Kyoto) advances three central claims. First, one-step lookahead (approximation in value space) is equivalent to a single Newton step for solving the Bellman equation. Second, ℓ-step lookahead corresponds to a Newton step preceded by (ℓ−1) successive over-relaxation iterations. Third, a **superlinear relationship** between approximation error ‖J̃ − J*‖ and performance error ‖J_μ̃ − J*‖ makes the performance error "small and often negligible."

The superlinear (quadratic) convergence result |K̃ − K*|²-boundedness is proven rigorously for the Riccati equation in LQR (Section 2.3 of the paper). For general nonlinear systems, Bertsekas himself states that "the analysis requires a more demanding mathematical treatment based on the machinery of abstract DP," deferring formal proofs to his monographs (*Lessons from AlphaZero*, Athena Scientific, 2022; *Abstract Dynamic Programming*, 2022). Crucially, footnote 5 acknowledges that "in this more general setting, the Bellman equation does not have the differentiability properties required to define the classical form of Newton's method," necessitating generalized Newton methods from the nonlinear analysis literature (Josephy 1979, Robinson 1980, Facchinei & Pang 2003). The paper also demands that the **first lookahead step be solved exactly** — any approximation destroys the Newton-step character. For complex nonlinear systems, this is a heroic assumption.

No published papers directly critique or reject the unification thesis. This likely reflects Bertsekas's stature (Bellman Heritage Award, von Neumann Prize) rather than unanimous agreement. However, several implicit challenges exist. Grüne's chapter "Dynamic Programming, Optimal Control and Model Predictive Control" in the *Handbook of Model Predictive Control* (Birkhäuser, 2019, pp. 29–52) confirms that "dynamic programming arguments are ubiquitous in the analysis of MPC schemes" — but frames DP as a **proof technique**, not a design methodology. This is a subtle but fundamental distinction from Bertsekas's stronger claim that MPC *is* a DP algorithm. Rawlings, Mayne, and Diehl's textbook *Model Predictive Control: Theory, Computation, and Design* (Nob Hill Publishing, 2nd ed., 2017) uses DP extensively in Chapter 2 to prove optimality and in Appendix C as background theory, but contains **no entries for reinforcement learning, policy iteration, rollout, or Newton's method for Bellman equations** in its index. Their operational perspective is unambiguous: MPC is solved via online numerical optimization (SQP, interior-point methods), not DP recursions.

The 2025 survey "Synthesis of Model Predictive Control and Reinforcement Learning" (arXiv:2502.02133, to appear in *Annual Reviews in Control*, 2026) notes that Bertsekas's work "shows relations between MPC and RL on a conceptual level" — the qualifier "conceptual" implying it may not address full practical complexity. The survey proposes its own systematic categorization of MPC-RL combinations, suggesting the unification is less clean than advertised.

---

## 2. Where model-free RL has definitively won

The empirical case against abandoning RL is formidable. The following results represent tasks where model-free RL succeeded at what MPC could not practically achieve.

**Dexterous manipulation.** OpenAI's "Solving Rubik's Cube with a Robot Hand" (Akkaya et al., arXiv:1910.07113, 2019) deployed a policy trained entirely in simulation on a 24-DoF Shadow Dexterous Hand. The contact dynamics of in-hand manipulation are too complex and discontinuous for tractable MPC formulation. The key innovation, Automatic Domain Randomization, produced emergent meta-learning behavior — the robot solved the cube even while wearing a rubber glove or having fingers tied together.

**Quadruped locomotion.** Lee et al. ("Learning Quadrupedal Locomotion over Challenging Terrain," *Science Robotics*, Vol. 5, No. 47, 2020) trained a blind proprioceptive controller that traversed mud, snow, rubble, and vegetation with **zero failures** across four 60-minute DARPA Subterranean Challenge missions. Miki et al. ("Learning Robust Perceptive Locomotion for Quadrupedal Robots in the Wild," *Science Robotics*, Vol. 7, No. 62, 2022) extended this with attention-based sensor fusion that automatically fell back to proprioception when cameras failed. MPC state-machine controllers had "escalated in complexity while falling short of the generality and robustness of animal locomotion."

**Humanoid locomotion.** Radosavovic et al. ("Real-World Humanoid Locomotion with Reinforcement Learning," *Science Robotics*, Vol. 9, No. 89, 2024) deployed a causal transformer policy on Agility Robotics' 30-DoF Digit, achieving zero-shot sim-to-real transfer across concrete, grass, and rubber surfaces. The RL policy **outperformed Agility's production MPC controller** across flat ground, steps, and unstable planks in simulation, with larger improvements on harder terrains.

**Tokamak fusion control.** Degrave et al. ("Magnetic Control of Tokamak Plasmas Through Deep Reinforcement Learning," *Nature*, Vol. 602, pp. 414–419, 2022) replaced an entire multi-layer control engineering pipeline for 19 magnetic coils with a single RL controller that produced diverse plasma configurations including simultaneous "droplet" plasmas — described as "one of the most challenging real-world systems to which RL has been applied."

**Superhuman drone racing.** Kaufmann et al. ("Champion-Level Drone Racing Using Deep Reinforcement Learning," *Nature*, Vol. 620, pp. 982–987, 2023) built Swift, which beat three human world champions in head-to-head races at speeds exceeding 100 km/h, recording the fastest lap time ever achieved on the course. Aerodynamic effects at the physical limits of flight make accurate modeling for MPC extremely difficult.

**Practical manipulation.** HIL-SERL (Luo et al., "Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning," *Science Robotics*, 2025) achieved **100% success rates** on diverse contact-rich tasks — Jenga extraction, timing belt assembly, RAM insertion — within just 1–2.5 hours of real-world training.

Tang et al.'s comprehensive survey ("Deep Reinforcement Learning for Robotics: A Survey of Real-World Successes," *Annual Review of Control, Robotics, and Autonomous Systems*, Vol. 8, pp. 153–188, 2025) confirms that **quadruped locomotion has reached "diverse real" deployment maturity**, while manipulation remains at "limited lab" to "diverse lab" stages. The common thread across all successes: RL excels when dynamics are too complex to model accurately, the task demands adaptation to unseen conditions, and massive parallel simulation is available.

---

## 3. Gros and Zanon's result undermines both camps' assumptions

The most theoretically provocative result in the MPC-RL debate comes from Gros and Zanon ("Data-Driven Economic NMPC Using Reinforcement Learning," *IEEE Transactions on Automatic Control*, Vol. 65, No. 2, pp. 636–648, 2020). They prove that an Economic NMPC scheme can deliver the **optimal policy of the real system even when using a wrong dynamics model**, provided its parameters (cost weights, constraint bounds, model parameters) are tuned via RL. The mechanism is precise: the MPC scheme's cost function, model, and constraints define a parametric nonlinear program. By adjusting these parameters to minimize Bellman error, the MPC policy becomes optimal even with incorrect dynamics — the wrong model is compensated by appropriately tuned cost and constraint parameters.

This result challenges both communities. It undermines the MPC community's assumption that model accuracy is essential, and it undermines the RL community's argument that model-free methods are needed when models are poor. The MPC structure itself provides sufficient inductive bias — constraint satisfaction, stability guarantees, physical structure — even during learning. Follow-up work established safety guarantees (Zanon & Gros, "Safe Reinforcement Learning Using Robust MPC," *IEEE TAC*, Vol. 66, pp. 3638–3652, 2021) and formal equivalence between MPC and MDP optimality criteria (Kordabad, Zanon & Gros, *IEEE TAC*, Vol. 69, No. 2, pp. 1149–1156, 2024).

This connects directly to Lambert et al.'s empirical identification of "Objective Mismatch in Model-based Reinforcement Learning" (*L4DC*, PMLR Vol. 120, 2020), which showed that **prediction accuracy and control performance are not necessarily correlated** — better models (by likelihood) do not always yield better policies. Gros and Zanon provide the theoretical explanation: model accuracy is *sufficient* but not *necessary* for optimal control. Together, these papers establish that the classical pipeline of "learn accurate model → plan with model" is fundamentally incomplete.

---

## 4. The computational arithmetic strongly favors RL at deployment

MPC requires solving an optimization problem at every control timestep. The computational cost scales as approximately **O(N(n_x + n_u)³)** per SQP iteration for dense systems, where N is the prediction horizon, n_x the state dimension, and n_u the control dimension. With structure-exploiting solvers like HPIPM (Frison & Diehl, *IFAC-PapersOnLine*, 2020), the cubic dependence on dimension remains but with smaller constants.

The state-of-the-art solver ecosystem is impressive but faces hard scaling limits. **acados** (Verschueren et al., *Mathematical Programming Computation*, 2021) achieves sub-millisecond solve times for small systems (n_x ≤ 6) using Real-Time Iteration SQP with HPIPM. **CasADi** (Andersson et al., *Mathematical Programming Computation*, 11(1):1–36, 2019) provides the de facto standard modeling language with automatic differentiation. **OSQP** (Stellato et al., *Mathematical Programming Computation*, 12(4):637–672, 2020) achieves 10× speedups over interior-point methods for convex QP subproblems. Yet even with these tools, practical dimensionality thresholds are stark:

- **n_x ≤ 12**: Real-time NMPC at kHz rates (quadrotors, vehicles). Solve times: sub-ms.
- **n_x = 12–30**: Real-time at 100–500 Hz with specialized solvers (quadruped reduced-order models).
- **n_x = 30–100**: Frontier territory. Whole-body humanoid MPC requires short horizons and runs at 10–50 Hz due to "heavy computation cost" (Katayama & Ohtsuka, *Advanced Robotics*, 2023).
- **n_x > 100**: Generally impractical for online MPC.

The MPC² paper (Wei et al., arXiv:2505.08238, 2025) makes this explicit. To control a **700-actuator musculoskeletal system**, the authors required hierarchical decomposition — a sampling-based MPC plans target postures in a reduced space while a proportional controller coordinates actuators. They acknowledge that MPC success has been "limited to low-dimensional systems." Even their hierarchical approach cannot achieve real-time control without "more powerful computing devices."

By contrast, an RL policy is a single neural network forward pass. A typical MLP policy (2–3 hidden layers, 256 units) runs in **~0.1–1 ms on CPU**, including on edge hardware like Raspberry Pi 4. This gap is not a constant factor — it widens super-linearly with dimensionality. For the 30-DoF Digit humanoid, the RL policy runs comfortably at 50 Hz while whole-body MPC would require 60+ state dimensions at cubic scaling. The deployment-time advantage is unambiguous for high-dimensional systems, though RL's massive offline training cost (days to weeks on GPU clusters) must be amortized.

---

## 5. Policy gradients win in three specific regimes

The evidence identifies three regimes where policy gradient methods hold clear advantages.

**High-dimensional continuous control.** The Radosavovic et al. (2024) result is the cleanest head-to-head comparison: RL outperforms a production MPC controller on the same hardware for the same humanoid robot. TD-MPC2 (Hansen et al., "TD-MPC2: Scalable, Robust World Models for Continuous Control," *ICLR 2024*) demonstrates that even model-based RL with MPC-style planning achieves SOTA across **104 continuous control tasks** with a single set of hyperparameters, including 21-DoF humanoid and 36-DoF dog locomotion — dimensions where pure online MPC is impractical.

**Complex multi-agent environments.** OpenAI Five (Berner et al., arXiv:1912.06680, 2019) defeated Dota 2 world champions using pure PPO at a scale — 80,000 ticks per game, 5 agents, partial observability, ~20,000 dimensional observations — that is fundamentally incompatible with any MPC formulation. AlphaStar (Vinyals et al., "Grandmaster level in StarCraft II using multi-agent reinforcement learning," *Nature*, 575:350–354, 2019) reached top 0.2% in StarCraft II with ~10²⁶ possible actions per step. These environments combine imperfect information, enormous action spaces, adversarial dynamics, and extremely long horizons — each individually sufficient to make MPC infeasible.

**Tasks where reward specification is easier than cost function design.** Ernst et al. (*IEEE Trans. SMC-B*, 39(2):517–529, 2009) directly compared RL and MPC on power oscillation damping, finding MPC had convergence problems while RL provided more robust solutions. Cai et al. (arXiv:1910.12047, 2019) showed DDPG outperforms MPC for adaptive cruise control when modeling errors are present. RL's tolerance for sparse, shaped, or classifier-based rewards (as in HIL-SERL's learned binary reward classifiers) provides flexibility that MPC's requirement for smooth, differentiable cost functions cannot match.

---

## 6. Decision-aware model learning is converging on a paradigm shift

The field is moving toward a consensus that **models should be learned for decision-making, not for prediction accuracy**. This represents the intellectual arc from Lambert et al.'s diagnosis to practical solutions.

The value equivalence principle (Grimm, Barreto, Singh & Silver, "The Value Equivalence Principle for Model-Based Reinforcement Learning," *NeurIPS 2020*) formalized why MuZero succeeds: two models are value-equivalent if they yield identical Bellman updates, regardless of whether they produce accurate state predictions. MuZero itself (Schrittwieser et al., "Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model," *Nature*, Vol. 588, pp. 604–609, 2020) demonstrated superhuman performance across 57 Atari games plus Go, Chess, and Shogi using a model that predicts only rewards, values, and policies — never raw observations.

Farahmand's Value-Aware Model Loss ("Value-Aware Loss Function for Model-based Reinforcement Learning," *AISTATS 2017*) and its iterative variant IterVAML (*NeurIPS 2018*) provided the first formal losses that align model learning with downstream value estimation. VaGraM (Voelcker et al., "Value Gradient weighted Model-Based Reinforcement Learning," *ICLR 2022*, spotlight) made this practical by re-weighting model errors with value function gradients, demonstrating robustness under limited model capacity and distracting state dimensions.

The TD-MPC line (Hansen et al., "Temporal Difference Learning for Model Predictive Control," *ICML 2022*; TD-MPC2, *ICLR 2024*) operationalizes decision-aware learning in continuous control: a Task-Oriented Latent Dynamics model jointly trains dynamics, rewards, values, and policy via temporal difference learning, then performs MPPI trajectory optimization at inference. TD-MPC2's single **317M-parameter agent** performing 80 tasks across multiple embodiments represents the current frontier.

Recent work unifies these approaches theoretically. Voelcker et al.'s (m,b)-VAML framework ("Calibrated Value-Aware Model Learning with Probabilistic Environment Models," *ICML 2025*) shows IterVAML and MuZero losses are members of a single parametric family. Wei et al.'s comprehensive taxonomy ("A Unified View on Solving Objective Mismatch in Model-Based Reinforcement Learning," *TMLR*, 2024) classifies 46 papers into four solution categories: distribution correction, control-as-inference, value-equivalence, and differentiable planning. The practical gap is narrowing but remains significant for contact-rich robotics and safety-critical domains.

---

## 7. Adaptive control is genuinely the ancestor of both communities

The question of whether adaptive control is "RL before it was called RL" has a nuanced answer. Annaswamy's definitive comparison ("Adaptive Control and Intersections with Reinforcement Learning," *Annual Review of Control, Robotics, and Autonomous Systems*, 6:65–93, 2023) concludes that both methods update parameters via "parametrized policy and gradient descent-like algorithms" with "a tremendous amount of similarity" in convergence and robustness analysis. The connection is genuine, not superficial.

However, **three key divergences** separate the traditions. Adaptive control assumes known model structure with unknown parameters, demands real-time stability via Lyapunov analysis, and operates on single trajectories. RL handles unknown structure, provides asymptotic optimality guarantees (regret bounds), and typically requires extensive offline training. The classical texts — Åström & Wittenmark (*Adaptive Control*, 2nd ed., 1995), Goodwin & Sin (*Adaptive Filtering Prediction and Control*, 1984), Ioannou & Sun (*Robust Adaptive Control*, 1996) — predate RL's formalization and do not use the term, but their self-tuning regulators are functionally online learning controllers.

Feldbaum's dual control theory (1960–61, *Avtomatika i Telemekhanika*) is the most direct classical predecessor of RL's exploration-exploitation tradeoff. Bar-Shalom & Tse ("Dual effect, certainty equivalence, and separation in stochastic control," *IEEE TAC*, 19(5):494–500, 1974) decomposed optimal control into three components: **nominal control** (certainty-equivalent exploitation), **caution** (reduce effort under uncertainty), and **probing** (inject excitation for learning). This decomposition directly parallels RL's framework but is more principled — probing is directed and information-seeking, unlike ε-greedy randomness. Mathematically, optimal dual control on belief space is equivalent to the Bayes-adaptive MDP formulation in RL.

Modern adaptive MPC integrates both traditions. Heirung et al. ("Dual adaptive model predictive control," *Automatica*, 80:340–348, 2017) derive a dual MPC that optimally combines probing with nominal control. Parsi et al. ("Dual adaptive MPC using an exact set-membership reformulation," *IFAC-PapersOnLine*, IFAC World Congress 2023) use strong duality for exact reformulation with robust constraint satisfaction. Zuliani et al. ("BP-MPC: Optimizing the Closed-Loop Performance of MPC using BackPropagation," arXiv:2312.15521, 2023) treat MPC as a differentiable policy and backpropagate through the optimization — effectively using gradient descent to tune MPC, as Gros and Zanon proposed from the RL side.

Recht's "A Tour of Reinforcement Learning: The View from Continuous Control" (*Annual Review of Control, Robotics, and Autonomous Systems*, 2:253–279, 2019) demonstrated that for LQR with unknown dynamics, model-based approaches (closer to adaptive control) are more sample-efficient than model-free RL, arguing that "theory and experiment demonstrate the role and importance of models and the cost of generality." The implication: adaptive control's structural assumptions buy efficiency; RL's generality costs samples.

---

## 8. State space models bring control theory full circle

The emergence of structured state space models as world model backbones creates a remarkable intellectual loop: control-theoretic state-space representations, formalized decades ago, are returning to control applications via deep learning.

**Drama** (Wang et al., "Drama: Mamba-Enabled Model-Based Reinforcement Learning Is Sample and Parameter Efficient," *ICLR 2025*, arXiv:2410.08893) is the first Mamba-based world model for MBRL, achieving competitive performance on the Atari100k benchmark with only **7 million parameters** — trainable on a laptop. The Mamba-2 backbone provides O(n) memory and computational complexity. **R2I** (Samsami et al., "Mastering Memory Tasks with World Models," *ICLR 2024*) integrates S4/S5 variants into DreamerV3, establishing SOTA on memory-intensive tasks and achieving superhuman performance on Memory Maze while running **up to 9× faster** than DreamerV3. S4WM (Deng et al., "Facing Off World Model Backbones: RNNs, Transformers, and S4," *NeurIPS 2023*) showed S4-based world models achieve accurate generation up to 500 steps where RNNs and transformers fail.

The theoretical foundation is HiPPO (Gu et al., "HiPPO: Recurrent Memory with Optimal Polynomial Projections," *NeurIPS 2020*), which derives **optimal** A matrices for linear dynamical systems that track polynomial projections of input history. The hidden state c(t) ∈ ℝ^N optimally summarizes the entire history — directly analogous to the sufficient statistic property of Kalman filter states. S4 (Gu et al., "Efficiently Modeling Long Sequences with Structured State Spaces," *ICLR 2022*) built on this with three equivalent views: continuous-time ODE, discrete recurrence, and convolution — precisely the duality exploited in digital control engineering. Mamba (Gu & Dao, *ICLR 2024*) makes parameters input-dependent, creating selective (time-varying) SSMs where the step-size parameter Δ functions as a generalized gate.

Bonassi et al. (arXiv:2312.06211, 2023) formally establish that "structured state-space models are deep Wiener models" — linear dynamics followed by static nonlinearity. This reveals a fundamental limitation: the core dynamics remain linear, with nonlinearity only in observation mappings. Whether this suffices for highly nonlinear physical systems is an open question. Additional gaps include the absence of formal stability certificates for SSM world models (unlike Lyapunov-based MPC guarantees), no existing work combining SSM-learned dynamics with MPC optimization despite the natural fit, and limited testing beyond Atari and DMC benchmarks. The connection between HiPPO's optimal memory initialization and optimal dynamics prediction — rather than history compression — remains unexploited.

---

## 9. Critical blind spots in the MPC-first framing

Several important perspectives are absent from the standard DP-unification narrative.

**The robotics community's practical verdict.** Sergey Levine's group at Berkeley has consistently demonstrated that end-to-end RL, not MPC, is the path to generalist robotic systems. The Open X-Embodiment collaboration aggregated ~1M demonstration trials across many robots; Levine advocates combining foundation models with RL fine-tuning, a paradigm that requires no explicit MPC. Todorov's position is more nuanced — he designed MuJoCo for model-based control but it became the standard platform for RL benchmarks, and his stochastic optimal control framework (Todorov, 2002) can support both interpretations.

**Game-playing successes are not edge cases.** OpenAI Five and AlphaStar are sometimes dismissed as irrelevant to control, but they demonstrate that model-free RL can handle environments orders of magnitude more complex than any MPC formulation — ~10²⁶ actions per step, 80,000 tick horizons, partial observability, and adversarial multi-agent dynamics. The "MPC is better" thesis has no answer for these domains.

**Economic MPC's quiet convergence with RL.** Grüne ("Economic receding horizon control without terminal constraints," *Automatica*, 49:725–734, 2013) showed economic MPC can be stable without terminal constraints under dissipativity. Economic MPC directly optimizes performance objectives rather than tracking references — making it structurally identical to RL's cumulative reward maximization. The Reiter et al. survey (arXiv:2502.02133, 2025) acknowledges that MPC and RL have "nearly complementary advantages."

**Representation learning is the shared bottleneck.** CURL (Laskin, Srinivas & Abbeel, *ICML 2020*) showed contrastive representation learning nearly closed the gap between pixel-based and state-based RL. DrQ-v2 (Yarats et al., arXiv:2107.09645, 2021) achieved this with simple random crop augmentation. Both MPC and RL require informative state representations from raw sensors — this shared bottleneck is more fundamental than the choice of planning algorithm.

**Offline RL erodes MPC's sample efficiency advantage.** Levine et al.'s tutorial ("Offline Reinforcement Learning: Tutorial, Review, and Perspectives on Open Problems," arXiv:2005.01643, 2020) showed that RL can learn from pre-collected datasets without online interaction, addressing the primary practical objection to RL (unsafe/expensive data collection). Conservative Q-Learning (Kumar et al., *NeurIPS 2020*) and Decision Transformer (Chen et al., *NeurIPS 2021*) operationalize this. Offline RL reduces RL's disadvantage relative to MPC while retaining its advantage of not requiring an explicit model.

---

## 10. LeCun's architectural predictions deserve scrutiny

LeCun's 2022 position paper ("A Path Towards Autonomous Machine Intelligence") proposed a modular cognitive architecture — world model (H-JEPA), actor, critic, configurator — that implicitly favors MPC-style planning in abstract representation spaces. The question is whether his track record supports confidence in this vision.

His record is **mixed**. Self-supervised learning, which he championed as "the dark matter of intelligence," became the dominant training paradigm — a spectacularly correct prediction. Energy-based models, advocated since at least 2006 (LeCun, Chopra & Hadsell, NIPS 2006 tutorial), were conceptually influential but never achieved standalone practical adoption; their ideas were absorbed into contrastive learning and diffusion models. His prediction about GANs as "the most interesting idea in the last 10 years" was correct for 2014–2021 but GANs were subsequently displaced by diffusion models.

**On LLMs, LeCun has been significantly wrong** — at least in the medium term. His claim that "auto-regressive LLMs are exponentially diverging diffusion processes" and that "nobody in their right mind will be using LLMs like the ones we have today within 3–5 years" has not been borne out. His assertion that a hypothetical "GPT-5000" trained only on text could never learn basic physical reasoning has been challenged by modern models. While his theoretical critique about compounding errors has mathematical validity, practical LLMs show surprising robustness through chain-of-thought reasoning and RLHF.

The JEPA research program shows genuine promise. I-JEPA (Assran et al., *CVPR 2023*) demonstrated efficient self-supervised image learning. V-JEPA (Bardes et al., arXiv:2404.08471, 2024) achieved SOTA on video understanding benchmarks (82.1% on Kinetics-400, +4 points over prior best). V-JEPA 2 (Assran et al., arXiv:2506.09985, 2025) scaled to 1M+ hours of video at 1B parameters and demonstrated initial robotics planning capabilities, bringing JEPA closer to the full cognitive architecture. However, **the full Objective-Driven AI architecture has not been implemented end-to-end**, and no published evidence demonstrates it works as proposed. LeCun's departure from Meta in November 2025 and founding of AMI Labs ($1.03B seed, $3.5B valuation, March 2026) represents his largest career bet — but results remain at least one year away by his own admission.

For the RL-vs-MPC debate, LeCun's vision implicitly supports structured world-model-based planning (MPC-adjacent) over model-free RL. His track record suggests he identifies important directions early but consistently overestimates the timeline for alternatives to displace incumbents.

---

## Conclusion: toward an honest synthesis

This critical examination reveals that the DP unification thesis is **formally correct but practically incomplete**. Five conclusions emerge that neither pure MPC nor pure RL advocates fully acknowledge.

First, Bertsekas's Newton's method interpretation provides genuine geometric insight for LQR but its extension to nonlinear systems requires unverified abstract DP machinery. The MPC community (Rawlings, Mayne, Diehl, Grüne) treats DP as a proof tool, not a design paradigm — and this pragmatic view better reflects operational practice.

Second, the empirical record decisively refutes "abandon RL." Quadruped locomotion, dexterous manipulation, fusion control, and drone racing represent **solved problems** by RL standards where MPC remains impractical. The computational cost argument — RL inference at ~1 ms versus MPC solving at ~10–100 ms for high-dimensional systems — grows super-linearly with dimensionality and cannot be closed by faster solvers alone.

Third, Gros and Zanon's result is genuinely remarkable and underappreciated: it proves that model accuracy is sufficient but not necessary, demolishing a core assumption of both the "you need good models" (MPC) and "models are hopeless" (model-free RL) camps. The decision-aware model learning program (VAML, VaGraM, TD-MPC, MuZero) is converging on the right principle — learn models for decisions, not predictions — but practical solutions for contact-rich robotics remain immature.

Fourth, adaptive control and dual control are genuine intellectual ancestors of RL, not mere historical curiosities. Feldbaum's exploration-exploitation decomposition is mathematically equivalent to Bayesian RL, and modern adaptive MPC (Heirung, Parsi, Zuliani) is integrating both traditions in ways the DP unification thesis does not capture.

Fifth, the most important open frontier is **not** choosing between RL and MPC but combining their complementary strengths: MPC's constraint satisfaction and stability guarantees with RL's scalability and adaptation. TD-MPC2, Gros–Zanon's RL-tuned MPC, and SSM-based world models all point toward this synthesis. The field's genuine blind spot is representation learning — the shared bottleneck that determines whether either approach works from raw sensory data — and the emerging SSM-based world models, which bring control theory full circle, offer a theoretically principled but empirically unproven path forward.