# Quantum Entanglement and Information Scrambling in Black Hole-Inspired Systems

<p align="center">
<strong>Quantum Information Science | Black Hole Physics | Quantum Chaos | Computational Physics</strong>
</p>

<p align="center">
<img src="results.png" alt="Entanglement entropy and information scrambling in chaotic and integrable quantum systems" width="100%">
</p>

## 1. Overview

Quantum entanglement and information scrambling are fundamental concepts connecting quantum information theory, many-body physics, and theoretical black hole physics.

Black holes are expected to exhibit extremely efficient information scrambling, where initially localized quantum information becomes distributed across the degrees of freedom of a complex quantum system.

Understanding these processes provides important insights into quantum chaos, black hole information dynamics, and the relationship between quantum mechanics and gravity.

This project investigates entanglement growth and information scrambling in black-hole-inspired quantum systems by comparing chaotic and integrable dynamics.

The computational analysis focuses on:

- Half-chain entanglement entropy.
- Page entropy and its theoretical benchmark.
- Out-of-time-order correlators (OTOCs).
- Spatial information propagation.
- Differences between chaotic and integrable quantum dynamics.
- Time evolution of quantum correlations.

The objective is to investigate how different dynamical regimes influence the generation, propagation, and distribution of quantum information.

## 2. Research Objectives

- Investigate quantum entanglement growth in many-body systems.
- Compare chaotic and integrable quantum dynamics.
- Calculate time-dependent half-chain entanglement entropy.
- Examine the approach toward the Page entropy benchmark.
- Investigate information scrambling through OTOCs.
- Analyze the spatial propagation of quantum information.
- Explore the relationship between quantum chaos and entanglement generation.
- Investigate theoretical connections between quantum information dynamics and black hole physics.
- Develop computational visualizations of many-body quantum dynamics.

## 3. Theoretical Background

### 3.1 Quantum Entanglement

Quantum entanglement describes correlations between quantum subsystems that cannot be represented as independent states.

For a bipartite quantum system:

\[
|\psi\rangle_{AB}
\]

the reduced density matrix of subsystem A is:

\[
\rho_A=\operatorname{Tr}_B(\rho_{AB})
\]

where the total density matrix is:

\[
\rho_{AB}=|\psi\rangle\langle\psi|
\]

The entanglement between subsystems can be quantified using the von Neumann entropy:

\[
S_A=-\operatorname{Tr}(\rho_A\log\rho_A)
\]

For a pure bipartite state:

\[
S_A=S_B
\]

Entanglement entropy provides a quantitative description of how quantum correlations develop between different regions of a many-body system.

### 3.2 Half-Chain Entanglement Entropy

The system is divided into two subsystems, with one half designated as subsystem A and the remaining half as subsystem B.

The half-chain entanglement entropy is:

\[
S_{1/2}(t)=
-\operatorname{Tr}
\left[
\rho_A(t)\log\rho_A(t)
\right]
\]

The time evolution of this quantity provides insight into the development of quantum correlations.

Different dynamical regimes can produce substantially different entanglement growth patterns.

### 3.3 Page Entropy

The Page entropy provides a theoretical benchmark for the entanglement entropy of a subsystem of a larger quantum system in a typical highly entangled pure state.

For a bipartite system with subsystem dimensions \(m\) and \(n\), where \(m\leq n\), the average entropy in natural logarithm units is:

\[
S_{\mathrm{Page}}=
H_{mn}-H_n-\frac{m-1}{2n}
\]

where:

\[
H_k=\sum_{j=1}^{k}\frac{1}{j}
\]

is the harmonic number.

For large subsystem dimensions, the Page entropy approaches the maximum possible entanglement entropy, subject to the subsystem dimension.

The Page benchmark is particularly relevant to discussions of black hole information dynamics and the entanglement structure of quantum systems.

### 3.4 Quantum Chaos

Quantum chaotic systems exhibit complex dynamical behavior and can efficiently distribute initially localized information across their degrees of freedom.

Quantum chaos is investigated through several indicators, including:

- Entanglement growth.
- Operator spreading.
- Out-of-time-order correlators.
- Spectral statistics.
- Sensitivity of quantum correlations to perturbations.

Chaotic dynamics are often associated with rapid entanglement generation and information scrambling.

### 3.5 Integrable Quantum Systems

Integrable systems possess additional conserved quantities and typically exhibit more constrained dynamical evolution.

Their information propagation and entanglement growth can differ substantially from those of chaotic systems.

Comparing integrable and chaotic regimes helps identify the role of dynamical complexity in quantum information spreading.

## 4. Out-of-Time-Order Correlators

Out-of-time-order correlators are important diagnostics for investigating quantum information scrambling.

A commonly used squared-commutator quantity is:

\[
C(t)=
-\left\langle
[W(t),V(0)]^2
\right\rangle
\]

where:

- \(W(t)\) is a time-evolved operator.
- \(V(0)\) is an initial operator.
- The commutator measures their noncommutativity.

The conventional OTOC can be expressed as:

\[
F(t)=
\left\langle
W^\dagger(t)V^\dagger(0)
W(t)V(0)
\right\rangle
\]

for suitable operator choices and state normalization.

In suitable normalized settings, a decreasing OTOC or increasing squared commutator indicates the spreading of initially localized quantum information.

The plotted diagnostic in this project is labelled:

\[
1-\mathrm{OTOC}
\]

This quantity is examined as a function of time and spatial position.

## 5. Computational Methodology

The project investigates the dynamics of two different quantum regimes:

### 5.1 Chaotic Dynamics

The chaotic regime is examined through:

- Time-dependent entanglement entropy.
- Growth toward the Page entropy benchmark.
- Spatial information propagation.
- OTOC evolution.
- Late-time entanglement behavior.

The objective is to examine how quantum correlations develop and spread throughout the system.

### 5.2 Integrable Dynamics

The integrable regime is analyzed using the same broad diagnostic framework.

The analysis investigates:

- Entanglement entropy growth.
- Differences in late-time entropy.
- Spatial propagation of information.
- OTOC behavior.
- Deviations from the Page entropy benchmark.

The comparison highlights the influence of dynamical structure on information scrambling.

### 5.3 Comparative Analysis

The principal comparison considers the following observables:

| Observable | Chaotic regime | Integrable regime |
|---|---|---|
| Entanglement growth | Rapid | More constrained |
| Late-time entropy | Approaches Page benchmark | Remains below benchmark |
| Information scrambling | Stronger | Weaker |
| Far-end OTOC diagnostic | Higher | Lower |
| Spatial propagation | More extensive | More restricted |

## 6. Computational Results

The displayed simulation reports the following late-time results:

| Diagnostic | Chaotic | Integrable |
|---|---:|---:|
| Late-time entropy | 2.93 | 1.53 |
| Page benchmark | 2.97 | 2.97 |
| Far-end OTOC | 0.97 | 0.04 |

### 6.1 Entanglement Entropy Evolution

The first visualization compares the time-dependent half-chain entanglement entropy.

The chaotic system reaches approximately:

\[
S_{\mathrm{chaotic}}\approx 2.93
\]

compared with the Page benchmark:

\[
S_{\mathrm{Page}}\approx 2.97
\]

The integrable system reaches approximately:

\[
S_{\mathrm{integrable}}\approx 1.53
\]

The displayed results indicate that the chaotic system develops substantially greater entanglement than the integrable system.

The proximity of the chaotic entropy to the Page benchmark is consistent with the development of a highly entangled state.

### 6.2 Spatial Information Scrambling: Chaotic Regime

The second visualization displays the spatial and temporal behavior of the chaotic system.

The heatmap illustrates the evolution of the plotted \(1-\mathrm{OTOC}\) diagnostic across different sites.

The reported far-end OTOC is:

\[
\mathrm{OTOC}_{\mathrm{far}}=0.97
\]

This indicates a strong far-end response under the project's OTOC convention.

The spatial visualization provides insight into how information scrambling develops across the system.

### 6.3 Spatial Information Scrambling: Integrable Regime

The third visualization shows the corresponding integrable dynamics.

The reported far-end OTOC is:

\[
\mathrm{OTOC}_{\mathrm{far}}=0.04
\]

Compared with the chaotic regime, the displayed integrable result exhibits a much weaker far-end response.

This difference illustrates the contrasting information propagation behavior of the two dynamical regimes.

### 6.4 Main Findings

The numerical results demonstrate three important observations:

1. The chaotic regime develops significantly greater half-chain entanglement entropy.
2. Its late-time entropy approaches the Page benchmark.
3. The far-end OTOC differs substantially between chaotic and integrable dynamics.

Together, these observations demonstrate the relationship between quantum dynamical complexity, entanglement generation, and information scrambling.

## 7. Scientific Interpretation

The comparison provides insight into the distinction between chaotic and integrable quantum systems.

The chaotic regime exhibits stronger entanglement generation and a greater far-end OTOC response in the displayed simulation.

The integrable regime exhibits more restricted entanglement growth and a weaker far-end response.

These observations are relevant to theoretical investigations of quantum thermalization, operator spreading, and black hole information dynamics.

Black holes are often discussed as exceptionally efficient quantum information scramblers. Studying simplified quantum many-body systems provides a way to investigate related information-theoretic behavior without directly simulating an astrophysical black hole.

## 8. Technology Stack

| Technology | Application |
|---|---|
| Python | Computational implementation |
| NumPy | Numerical calculations |
| Matplotlib | Scientific visualization |
| Quantum information theory | Entanglement and scrambling analysis |
| Quantum many-body physics | Dynamical modeling |
| Numerical simulation | Time evolution and diagnostics |

The exact implementation dependencies should be confirmed against the repository's source files.

## 9. Installation and Execution

### Requirements

Install the dependencies used by the implementation:

```bash
pip install numpy matplotlib
```

Additional packages may be required depending on the implementation.

### Execution

```bash
python main.py
```

The script produces the numerical diagnostics and visualization of the chaotic and integrable regimes.

### Expected Outputs

- Time-dependent half-chain entropy.
- Page entropy comparison.
- Chaotic-regime OTOC heatmap.
- Integrable-regime OTOC heatmap.
- Late-time entropy estimates.
- Far-end OTOC diagnostics.
- Combined scientific visualization.

## 10. Research Applications

### Black Hole Physics

- Black hole information dynamics.
- Quantum information scrambling.
- Page entropy and information-theoretic models.
- Theoretical studies of black hole thermalization.
- Connections between quantum chaos and gravity.

### Quantum Computing and Quantum Information

- Quantum many-body simulation.
- Entanglement dynamics.
- Operator spreading.
- Quantum information propagation.
- Quantum chaos diagnostics.

### Theoretical and Computational Physics

- Non-equilibrium quantum dynamics.
- Integrable and chaotic systems.
- Quantum statistical mechanics.
- Entanglement-based diagnostics.
- Numerical modeling of complex quantum systems.

## 11. Limitations

The computational results should be interpreted within the scope of the implemented quantum model.

Important considerations include:

- A black-hole-inspired quantum model is not a direct simulation of an astrophysical black hole.
- Approaching the Page entropy benchmark does not independently establish black hole evaporation or resolve the information paradox.
- OTOC interpretation depends on operator definitions, state preparation, normalization, and the plotted convention.
- The reported far-end values should be interpreted using the precise OTOC definition in the implementation.
- Finite system size can influence entanglement growth and late-time behavior.
- Numerical results depend on the chosen Hamiltonian, initial conditions, and evolution parameters.

## 12. Future Research Directions

### Quantum Chaos

- Investigate Lyapunov behavior in quantum systems.
- Compare different chaotic Hamiltonians.
- Study spectral statistics and level-spacing distributions.
- Investigate operator growth and scrambling times.

### Black Hole Information Physics

- Explore Page-curve-inspired quantum models.
- Investigate quantum information recovery.
- Study random unitary models of information scrambling.
- Explore connections to holographic quantum systems.

### Quantum Computing

- Implement scrambling dynamics using quantum circuits.
- Investigate entanglement measurements on quantum hardware.
- Explore quantum circuit complexity.
- Study noise and decoherence effects on scrambling diagnostics.

### Advanced Computational Physics

- Investigate finite-size scaling.
- Compare different initial quantum states.
- Examine Rényi entanglement entropies.
- Investigate different OTOC definitions and operator choices.
- Compare different models of integrability and quantum chaos.

## 13. Research Significance

This project investigates the relationship between quantum entanglement, information scrambling, and chaotic many-body dynamics through a comparison of chaotic and integrable quantum systems.

By examining half-chain entanglement entropy, Page entropy, and OTOC behavior, the computational framework explores how quantum information becomes distributed across a many-body system.

The results connect quantum information science with theoretical black hole physics, quantum chaos, and computational physics.

## References and Further Reading

1. Bhattacharyya, A., Joshi, L. Kh., and Sundar, B. *Quantum information scrambling: from holography to quantum simulators*. European Physical Journal C (2022). https://doi.org/10.1140/epjc/s10052-022-10377-y

2. Page, D. N. *Average entropy of a subsystem*. Physical Review Letters 71, 1291 (1993). https://doi.org/10.1103/PhysRevLett.71.1291

3. Hayden, P. and Preskill, J. *Black holes as mirrors: quantum information in random subsystems*. Journal of High Energy Physics (2007). https://doi.org/10.1088/1126-6708/2007/09/120

## Author

**Srikanth Shanmugam**

Computational Physics | Quantum Information Science | Theoretical Astrophysics

- GitHub: https://github.com/srikth
- Portfolio: https://srikth.github.io

---

**Project Status:** Completed computational implementation with chaotic and integrable dynamics, entanglement entropy analysis, Page benchmark comparison, and spatial OTOC visualization.

**Research Classification:** Quantum Information Science, Quantum Chaos, Black Hole-Inspired Quantum Systems, and Computational Theoretical Physics.
