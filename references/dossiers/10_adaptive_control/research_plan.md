# Research Plan: Adaptive Control — MRAC, Self-Tuning Regulator, L1 Adaptive, Dual Control

Build a curated, primary-source-grounded dossier covering classical and
modern adaptive control — controllers whose own parameters are adjusted
online to maintain performance despite plant uncertainty. Scope: ~12-18
references across 5 sub-areas, feeding the Adaptive Control worksheet in
`evidence_matrix.md` and bridging classical control with modern learning-
based / dual-control methods.

## Sub-areas

- A1. MRAC fundamentals & Lyapunov-based stability analysis
  - Source types: textbook, journal (Automatica, IEEE TAC), early proceedings
  - Notes: Model-Reference Adaptive Control (MRAC) origin (Whitaker MIT
    1958 "MIT rule"), Lyapunov-based redesign (Parks 1966), Narendra &
    Annaswamy stable-MRAC monograph. Focus on the direct-adaptive line:
    no explicit parameter identification, just gradient/Lyapunov update
    of controller gains driving tracking error to zero.

- A2. Self-tuning regulators & indirect adaptive control
  - Source types: journal (Automatica), textbook
  - Notes: Åström & Wittenmark 1973 STR (recursive least-squares plant ID
    + minimum-variance certainty-equivalent control). The indirect line:
    identify the plant online, then feed parameters into a fixed control
    design (placement, minimum-variance, GPC). Covers Goodwin & Sin
    (1984) and Ljung's connections to system identification.

- A3. Robust adaptive control (σ-modification, e-modification, projection)
  - Source types: journal (IEEE TAC, Automatica), textbook
  - Notes: Standard MRAC suffers parameter drift under unmodeled dynamics
    + bounded disturbances. Ioannou & Kokotović σ-modification, Narendra
    & Annaswamy e-modification, parameter projection. Establishes bounded
    parameter estimates and bounded tracking error in face of robustness
    failures observed in Rohrs 1985.

- A4. L1 adaptive control
  - Source types: ACC / CDC conference proceedings, journal (IEEE TAC),
    SIAM book
  - Notes: Cao & Hovakimyan low-pass-filtered architecture, claimed by its
    authors to decouple fast adaptation from robustness (disputed: Ioannou
    et al. 2014, Ortega & Panteley 2016). The L1 norm condition gives a
    transient-performance bound predictable from design parameters
    rather than asymptotic-only. Hovakimyan & Cao 2010 SIAM book is the
    consolidated reference; flight-control applications (NASA AirSTAR,
    F-16) are demonstrators.

- A5. Dual control & active-learning bridge to modern stochastic MPC
  - Source types: journal (Avtomatika i Telemekhanika translations),
    Annual Reviews
  - Notes: Fel'dbaum (1960-61) original dual-control papers: for stochastic
    systems with unknown parameters, the input must both regulate the plant
    and probe it. Mesbah 2018 surveys modern descendants: stochastic MPC
    with active uncertainty learning, certainty-equivalent vs cautious
    vs dual approximations. Provides the conceptual bridge to model-
    based RL exploration.

## Out-of-scope

- **Reinforcement learning & approximate DP** — Adaptive Dynamic
  Programming (ADP) and actor-critic with parameter adaptation overlap
  conceptually but are covered in `02_dqn_family/`, `03_policy_gradient_
  ac/`, and `07_model_based_rl/`. We cite Sutton & Barto's framing only
  in passing.
- **Gain scheduling & LPV (linear-parameter-varying) control** — Classical
  scheduling on a measured exogenous variable; doesn't update parameters
  from output error. Separate body of work.
- **Iterative learning control (ILC)** — Repeats-domain adaptation across
  trials, not continuous online; separate community.
- **System identification as a pure topic** — We cite Ljung only where
  used inside indirect adaptive control. Pure ID methodology (subspace,
  prediction error, frequency-domain) is its own field.
- **Extremum-seeking control** — Adapts to optimize a steady-state map
  rather than track a reference; separate plan-worthy topic.
- **Set-membership / interval-based adaptive control** — Specialized
  worst-case-set-based identifier+controller designs; deferred.
- **Adaptive backstepping & nonlinear adaptive control beyond MRAC** —
  Krstić, Kanellakopoulos & Kokotović backstepping has its own textbook
  and methodology; cited for context but not central scope here.

## Claim family taxonomy

- `foundation` — Foundational origin papers and canonical textbooks
  defining MRAC, STR, dual control, or L1 adaptive control as research
  programs.
- `algorithm` — A specific adaptive controller: MIT-rule MRAC, Lyapunov-
  MRAC, recursive-LS STR, minimum-variance STR, L1 adaptive, dual control
  approximation.
- `robustness` — Modifications addressing parameter drift / disturbance
  sensitivity: σ-modification, e-modification, projection, dead-zone,
  composite adaptive control.
- `pedagogy` — Textbook chapters, monographs, lecture notes covering the
  adaptive-control canon for graduate study.
- `application` — Flight-control, process-control, or robotics
  applications of adaptive controllers (NASA AirSTAR L1 demos, etc.).
- `bridge` — Survey / position papers connecting classical adaptive
  control to modern stochastic MPC, dual control, or learning-based
  control. Methodologically distinct from pure-adaptive algorithm papers.

## Known landmark papers

- `astrom1973self` — Åström & Wittenmark "On self-tuning regulators"
  (Automatica 1973). Defines the self-tuning regulator (recursive LS
  ID + minimum-variance certainty-equivalent control).
- `astrom1995adaptive` — Åström & Wittenmark "Adaptive Control" 2nd ed.
  (Addison-Wesley 1995). Canonical textbook covering both MRAC and STR
  with stability theory.
- `ioannou1996robust` — Ioannou & Sun "Robust Adaptive Control" (Prentice-
  Hall 1996, Dover 2012). Definitive treatment of the robustness
  modifications and Lyapunov-based analysis.
- `narendra1989stable` — Narendra & Annaswamy "Stable Adaptive Systems"
  (Prentice-Hall 1989). MRAC monograph with full Lyapunov stability
  proofs and persistence-of-excitation analysis.
- `cao2008l1` — Cao & Hovakimyan "Design and analysis of a novel L1
  adaptive controller" (ACC 2006-2008). L1 adaptive control architecture,
  claimed to decouple adaptation rate from robustness.
- `hovakimyan2010l1` — Hovakimyan & Cao "L1 Adaptive Control Theory:
  Guaranteed Robustness with Fast Adaptation" (SIAM 2010). Consolidated
  L1 reference monograph.
- `feldbaum1961dual` — Fel'dbaum "Dual control theory I-IV" (Avtomatika
  i Telemekhanika 1960-61). Origin of the dual-control problem:
  the input must both regulate the plant and probe it, for stochastic optimal
  control with unknown parameters.
- `mesbah2018stochastic` — Mesbah "Stochastic model predictive control
  with active uncertainty learning" (Annual Reviews in Control 2018).
  Modern dual-control descendant — bridges adaptive control to current
  stochastic MPC + learning-based control literature.
