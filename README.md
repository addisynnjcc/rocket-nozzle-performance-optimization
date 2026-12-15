# Rocket Nozzle Performance and Expansion-Ratio Optimization

**Author:** Addisyn Carruthers  
**Institution:** Old Dominion University  
**Course:** MAE 417 – Propulsion Systems  
**Completed:** November 19, 2026  
**Project Type:** Computational Aerospace Engineering Research

---

## Abstract

This computational engineering investigation examines the influence of nozzle expansion ratio and atmospheric pressure on the theoretical propulsion performance of a fixed-throat-area converging-diverging rocket nozzle.

Two steady-state, one-dimensional, adiabatic, and isentropic computational formulations were developed in Python: a calorically perfect ideal-gas model and a Cantera-based model incorporating temperature-dependent thermodynamic properties for a prescribed H₂O/CO₂ gas mixture.

The investigation integrates standard-atmosphere modeling, compressible-flow theory, numerical root finding, parametric analysis, bounded optimization, sensitivity studies, and conservation-based verification.

The results demonstrate that a nozzle geometry optimized for a single operating condition is not necessarily representative of the most suitable geometry across a prescribed altitude range. Particular emphasis is placed on the relationship between mathematical optimization, underlying physical assumptions, and practical engineering limitations.

## Engineering Objectives

- Develop and verify a computational atmospheric boundary-condition model.
- Implement and compare constant-property and temperature-dependent thermodynamic formulations.
- Investigate the relationship between nozzle geometry and theoretical propulsion performance.
- Evaluate the influence of atmospheric conditions on nozzle performance.
- Examine the distinction between operating-point optimization and fixed-geometry design trade-offs.
- Assess sensitivity to chamber conditions and altitude-weighting assumptions.
- Verify numerical solutions through conservation relationships and residual analysis.
- Identify the physical limitations of idealized computational predictions.

## Theoretical Foundation

The investigation draws upon fundamental principles of aerospace propulsion, thermodynamics, fluid mechanics, and numerical analysis.

### Compressible-Flow Theory

The nozzle formulations incorporate conservation of mass and energy, isentropic expansion, sonic throat conditions, and supersonic flow relationships.

The analysis distinguishes the contributions of exhaust momentum and exit-plane pressure to total theoretical thrust. This distinction provides a physical basis for interpreting performance trends under changing atmospheric conditions.

### Thermodynamic Modeling

Two independent computational formulations were investigated:

| Model | Formulation |
|---|---|
| Calorically perfect ideal gas | Constant specific-heat ratio and gas constant |
| Cantera-based formulation | Temperature-dependent thermodynamic properties and frozen gas composition |

The comparison evaluates the influence of differing thermodynamic assumptions on predicted flow properties and performance.

The Cantera formulation does not represent chemical equilibrium combustion or finite-rate chemical kinetics. The prescribed gas composition is a simplified working-fluid approximation.

### Atmospheric Modeling

A standard-atmosphere model provides altitude-dependent pressure and temperature boundary conditions.

The atmospheric analysis incorporates piecewise temperature behavior and the corresponding variation in ambient pressure. These relationships establish the environmental conditions required for the comparative nozzle investigation.

## Computational Methodology

The computational investigation was organized into the following analytical stages:

1. Project definition and preliminary theoretical research.
2. Atmospheric boundary-condition modeling.
3. Development of the ideal-gas nozzle formulation.
4. Development of the Cantera thermodynamic formulation.
5. Comparative baseline performance assessment.
6. Parametric investigation of nozzle geometry.
7. Numerical optimization and fixed-geometry trade studies.
8. Chamber-condition and altitude-weighting sensitivity analysis.
9. Conservation-based and numerical verification.
10. Engineering interpretation and technical documentation.

The computational framework was implemented in Python using Visual Studio Code and scientific computing libraries.

## Engineering Results and Discussion

### Atmospheric Behavior

The atmospheric model reproduces the expected decrease in ambient pressure with increasing altitude and the piecewise temperature behavior associated with the troposphere and lower stratosphere.

![Atmospheric Pressure](results/figures/Atmospheric%20Pressure%20vs.%20Altitude.png)

*Figure 1. Atmospheric pressure variation with geometric altitude.*

![Atmospheric Temperature](results/figures/Atmospheric%20Temperature%20vs.%20Altitude.png)

*Figure 2. Atmospheric temperature variation with geometric altitude.*

### Comparative Thermodynamic Assessment

The ideal-gas and Cantera formulations exhibit consistent qualitative physical behavior while producing different quantitative predictions.

These differences reflect the combined influence of thermodynamic property assumptions, predicted mass flow, and calculated exhaust conditions.

The comparison also demonstrates the importance of distinguishing total thrust from specific impulse when evaluating propulsion performance.

Agreement in qualitative behavior does not establish equivalence between the two thermodynamic formulations.

### Engineering Design Trade-Offs

The investigation demonstrates that operating-point optimization and fixed-geometry optimization represent distinct engineering objectives.

A mathematical optimum is conditional on the selected objective function, environmental conditions, model assumptions, and imposed design constraints.

The fixed-geometry investigation further illustrates the importance of explicitly defining the operating conditions and weighting assumptions associated with an engineering design objective.

### Sensitivity Analysis

Sensitivity investigations were conducted to examine the dependence of computational predictions on chamber conditions and altitude-weighting assumptions.

These studies demonstrate that an optimized mathematical result should not be interpreted independently of its underlying assumptions.

The altitude-weighting scenarios represent illustrative operating-condition preferences rather than a validated flight trajectory.

## Computational Verification

Verification activities were incorporated throughout the investigation to assess numerical consistency and adherence to the governing physical relationships.

The verification framework includes:

- Atmospheric reference-condition assessment.
- Conservation of mass.
- Conservation of energy.
- Isentropic consistency.
- Numerical solver residual assessment.
- Optimization consistency checks.
- Interpretation of active numerical constraints.

The verification results support the internal consistency of the implemented mathematical formulations.

However, computational verification does not constitute experimental validation. Agreement with imposed conservation relationships does not independently establish the accuracy of neglected physical phenomena.

## Modeling Assumptions and Limitations

The computational models represent an idealized academic investigation.

Principal assumptions and limitations include:

- Steady-state flow.
- One-dimensional flow representation.
- Adiabatic and isentropic expansion.
- Fixed throat area.
- Prescribed chamber conditions.
- Simplified working-fluid composition.
- Frozen composition in the Cantera formulation.
- Absence of experimental validation.

The investigation does not incorporate multidimensional flow, detailed nozzle contour development, viscous losses, shock-induced flow separation, structural loading, thermal management, manufacturing constraints, or trajectory analysis.

Consequently, the computational results should be interpreted within the scope of the governing assumptions rather than as predictions of flight-qualified hardware performance.

## Repository Organization

| Directory | Contents |
|---|---|
| [documentation](documentation/) | Original project definition, preliminary research, analytical calculations, and final technical report |
| [src](src/) | All 19 original Python computational scripts |
| [results](results/) | Engineering figures, numerical results, and verification records |
| [results/figures](results/figures/) | All 22 original engineering visualizations |
| [results/tables](results/tables/) | Final numerical engineering results |
| [results/verification](results/verification/) | Original model and optimization verification records |
| [presentation](presentation/) | Original technical presentation slides |

## Technical Competencies

| Engineering Discipline | Demonstrated Competencies |
|---|---|
| Aerospace Propulsion | Nozzle theory and theoretical propulsion performance assessment |
| Thermodynamics | Isentropic processes, energy conservation, and temperature-dependent properties |
| Fluid Mechanics | Compressible flow, sonic conditions, and supersonic expansion |
| Scientific Computing | Python programming and computational model development |
| Numerical Methods | Root finding, bounded optimization, and residual assessment |
| Engineering Analysis | Parametric studies and sensitivity investigations |
| Verification | Conservation-based computational verification |
| Data Visualization | Scientific plotting and interpretation of engineering trends |
| Technical Communication | Scholarly reporting and formal technical presentation |

## Software and Computational Tools

- Python
- Visual Studio Code
- NumPy
- SciPy
- Matplotlib
- Cantera

## Engineering Significance

This project demonstrates the integration of fundamental engineering theory with computational modeling, numerical analysis, systematic verification, and technical communication.

Rather than treating numerical optimization as an isolated mathematical exercise, the investigation emphasizes the importance of interpreting computational results in the context of physical behavior, modeling assumptions, objective-function selection, and engineering constraints.

The project provides a documented example of the application of aerospace engineering principles within a structured computational research process.

## References

The original technical report contains the complete scholarly references supporting this investigation, including literature and technical resources from NASA Glenn Research Center, the U.S. Standard Atmosphere, Cantera, and published research concerning nozzle flow behavior.

See the [original engineering documentation](documentation/) for the complete reference list, theoretical development, and technical discussion.

## Authorship

This project was completed by Addisyn Carruthers as part of MAE 417 – Propulsion Systems at Old Dominion University.

The original engineering documentation, computational source code, generated figures, numerical results, verification records, and technical presentation slides are preserved within this repository.

A recorded oral presentation was also completed as part of the original academic project but has been intentionally excluded from this public repository.

Third-party computational libraries retain their respective authorship and licensing terms.
