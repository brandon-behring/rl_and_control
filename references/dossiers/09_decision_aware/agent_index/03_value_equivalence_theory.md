# Value-Equivalence Theory — Grimm-Barreto-Singh-Silver line

Theoretical characterization of the equivalence class of dynamics
models that induce identical Bellman backups over a chosen policy /
value class. Explains how a learned model can differ from the true
environment and still give the same Bellman updates for the chosen policies
and functions; the larger this set, the fewer such models remain.

## C1. The value-equivalence principle and refinements

- **Value Equivalence Principle (VE)** — Grimm, Barreto, Singh & Silver (NeurIPS 2020).
  - **Source:** https://arxiv.org/abs/2011.03506
  - **Code:** —
  - **Mechanism:** Defines two models as value-equivalent w.r.t. policy set Π and value-function class V if they produce identical Bellman backups for every (π, v) ∈ Π × V.
  - **Result:** Establishes that the space of useful models for value-based planning is far larger than the singleton {true dynamics}; provides theoretical justification for radically simplified learned models.
  - **Status:** Unverified.

- **Proper Value Equivalence** — Grimm, Barreto, Farquhar, Silver & Singh (NeurIPS 2021).
  - **Source:** https://arxiv.org/abs/2106.10316
  - **Code:** —
  - **Mechanism:** Takes the order of equivalence to infinity: a model is properly equivalent for a policy set Π when every π in Π has the same value function in the model as in the environment.
  - **Result:** In general the class does not shrink to the true model, whereas order-one equivalence for all policies and all functions does. The authors argue that, absent further information about the environment or the agent, the class for all deterministic policies is the largest one guaranteed to give optimal planning.
  - **Status:** Unverified.

- **Approximate Value Equivalence** — Grimm, Barreto & Singh (NeurIPS 2022).
  - **Source:** https://proceedings.neurips.cc/paper_files/paper/2022/hash/d53538ba21c05fa361d2b21704172753-Abstract-Conference.html
  - **Code:** —
  - **Mechanism:** Extends VE to the regime where exact equivalence is unattainable; bounds planning suboptimality of an ε-value-equivalent model in terms of the approximation error.
  - **Result:** Bounds the performance of approximately value-equivalent models for arbitrary sets of functions, and shows in experiments that an agent with limited capacity can do better with a more accurate model for a smaller set of functions than with a less accurate model for a larger set.
  - **Status:** Unverified.
