# Decision-Aware — Value-Equivalence Theory

The Grimm-Barreto-Singh-Silver line of theoretical work that
characterizes the equivalence class of dynamics models inducing
identical Bellman backups over a chosen policy/value class. Explains
how a learned model can differ from the true environment and still give
the same Bellman updates for the chosen policies and functions; the
larger this set, the fewer such models remain.

## C1. The value-equivalence principle and its refinements

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| The Value Equivalence Principle for Model-Based Reinforcement Learning | Grimm, Barreto, Singh & Silver (2020) | NeurIPS 2020 | arXiv:2011.03506 | — | Defines two models as value-equivalent (VE) with respect to a set of policies and value functions when they yield identical Bellman backups across that set. | Establishes that the space of useful models for value-based planning is far larger than the singleton {true dynamics}; provides theoretical justification for radically simplified learned models. |
| Proper Value Equivalence | Grimm, Barreto, Farquhar, Silver & Singh (2021) | NeurIPS 2021 | arXiv:2106.10316 | — | Takes the order of equivalence to infinity: a model is properly equivalent for a policy set Π when every π in Π has the same value function in the model as in the environment. | In general the class does not shrink to the true model, whereas order-one equivalence for all policies and all functions does. The authors argue that, absent further information about the environment or the agent, the class for all deterministic policies is the largest one guaranteed to give optimal planning. |
| Approximate Value Equivalence | Grimm, Barreto & Singh (2022) | NeurIPS 2022 | (no arXiv) | — | Extends VE to the regime where exact equivalence is unattainable; bounds the planning suboptimality of an ε-value-equivalent model in terms of the approximation error. | Bounds the performance of approximately value-equivalent models for arbitrary sets of functions, and shows in experiments that an agent with limited capacity can do better with a more accurate model for a smaller set of functions than with a less accurate model for a larger set. |
