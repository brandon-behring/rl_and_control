# Decision-Aware — Value-Equivalence Theory

The Grimm-Barreto-Singh-Silver line of theoretical work that
characterizes the equivalence class of dynamics models inducing
identical Bellman backups over a chosen policy/value class. Explains
why MuZero's learned model can diverge arbitrarily from the true
environment dynamics yet still produce optimal-quality plans.

## C1. The value-equivalence principle and its refinements

| Title | Authors (year) | Venue | arXiv/DOI | GitHub | One-line description | Key contribution |
|-------|----------------|-------|-----------|--------|----------------------|------------------|
| The Value Equivalence Principle for Model-Based Reinforcement Learning | Grimm, Barreto, Singh & Silver (2020) | NeurIPS 2020 | arXiv:2011.03506 | — | Defines two models as value-equivalent (VE) with respect to a set of policies and value functions when they yield identical Bellman backups across that set. | Establishes that the space of useful models for value-based planning is far larger than the singleton {true dynamics}; provides theoretical justification for radically simplified learned models. |
| Proper Value Equivalence | Grimm, Barreto, Farquhar, Silver & Singh (2021) | NeurIPS 2021 | arXiv:2106.10316 | — | Strengthens VE by requiring equivalence to hold for *all* value functions, not just a chosen subset — eliminating the dependence on the value-function class. | Reformulates the equivalence in terms of value functions alone; the proper-VE class is the smallest model class that guarantees correct planning across any policy. |
| Approximate Value Equivalence | Grimm, Barreto & Singh (2022) | NeurIPS 2022 | (no arXiv) | — | Extends VE to the regime where exact equivalence is unattainable; bounds the planning suboptimality of an ε-value-equivalent model in terms of the approximation error. | Provides approximation-error bounds: shows that proxy losses approximating value-equivalence yield bounded planning regret, justifying their use in practical algorithms like MuZero and IterVAML. |
