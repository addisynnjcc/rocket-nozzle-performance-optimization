# Engineering Results

## Overview

This directory contains the original computational results generated during the MAE 417 Rocket Nozzle Optimization project at Old Dominion University.

The preserved engineering results document the progression from atmospheric model development and baseline thermodynamic analysis through comparative performance assessment, mathematical optimization, sensitivity investigations, and computational verification.

The results provide a documented connection between the governing theoretical relationships, computational implementation, numerical findings, and engineering conclusions presented in the final technical report.

## Results Inventory

| Directory | Contents | Original Files |
|---|---|---:|
| [figures](figures/) | Engineering figures and computational visualizations | 22 |
| [tables](tables/) | Consolidated numerical engineering results | 1 |
| [verification](verification/) | Computational verification and numerical consistency records | 2 |
| **Total** | **Original engineering results** | **25** |

All original results are organized according to their principal documentation and analytical functions.

## 1. Engineering Figures

**Directory:** [figures](figures/)

This directory contains 22 original engineering figures generated throughout the computational investigation.

The figures communicate relationships between atmospheric conditions, thermodynamic properties, theoretical performance quantities, mathematical objectives, and numerical constraints.

The visualizations were developed using Matplotlib and support the interpretation of the computational results presented in the final technical report.

### Figure Classifications

| Analytical Category | Engineering Purpose |
|---|---|
| Atmospheric modeling | Characterization of environmental boundary conditions |
| Baseline nozzle analysis | Interpretation of fundamental compressible-flow relationships |
| Comparative performance | Assessment of differences between ideal-gas and Cantera formulations |
| Altitude-dependent analysis | Investigation of environmental influences on theoretical performance |
| Mathematical optimization | Visualization of constrained numerical results |
| Fixed-geometry trade studies | Comparison of alternative theoretical configurations |
| Sensitivity analysis | Assessment of dependence on prescribed model parameters and assumptions |
| Computational verification | Visualization of numerical and physical-consistency relationships |

The figures directory contains individual documentation describing the engineering purpose and interpretation of each visualization.

## 2. Numerical Engineering Results

**Directory:** [tables](tables/)

**Original file:** [Final Engineering Results.txt](tables/Final%20Engineering%20Results.txt)

The consolidated numerical results provide a structured record of the principal computational findings.

The results are organized into the following analytical categories:

- Baseline ideal-gas and Cantera performance comparison.
- Sea-level mathematical optimization.
- Continuous fixed-geometry investigation.
- Altitude-weighting sensitivity.
- Chamber-pressure sensitivity.
- Chamber-temperature sensitivity.

The numerical results support the quantitative comparisons and engineering conclusions presented in the final technical report.

The associated source code includes a dedicated results-consolidation script that organizes previously recorded numerical findings into a formatted engineering summary.

The consolidated results should therefore be distinguished from a dynamically regenerated simulation output.

See [final_results_summary.py](../src/final_results_summary.py) for the associated reporting implementation.

## 3. Computational Verification Records

**Directory:** [verification](verification/)

The verification records document the numerical and physical-consistency assessments conducted during the computational investigation.

| File | Engineering Purpose |
|---|---|
| [Nozzle Model Verification.txt](verification/Nozzle%20Model%20Verification.txt) | Documentation of conservation-based and numerical consistency checks |
| [Optimization Verification.txt](verification/Optimization%20Verification.txt) | Documentation of the physical-consistency assessment associated with constrained numerical solutions |

The verification framework addresses the internal consistency of the implemented mathematical models.

Principal verification categories include:

- Conservation of mass.
- Conservation of energy.
- Isentropic consistency.
- Numerical residual assessment.
- Pressure-matching consistency.
- Identification of constraint-limited solutions.

These records provide supporting evidence for the computational methodology and engineering conclusions.

Verification establishes consistency with the implemented mathematical relationships. It does not independently establish agreement with experimental measurements or validate the physical assumptions of the models.

## 4. Analytical Progression

The engineering results follow a structured computational research process.

### Stage 1 — Environmental Boundary Conditions

The atmospheric model establishes the temperature and pressure relationships required for the subsequent computational investigations.

The corresponding visualizations support assessment of expected atmospheric behavior and provide context for interpreting altitude-dependent results.

### Stage 2 — Foundational Thermodynamic Analysis

The ideal-gas and Cantera-based formulations establish two computational representations of the same idealized engineering problem.

The baseline results provide a reference for interpreting differences associated with the respective thermodynamic assumptions.

### Stage 3 — Comparative Performance Assessment

The comparative results examine the influence of atmospheric conditions and thermodynamic modeling assumptions on theoretical performance.

The analysis distinguishes thrust from specific impulse and recognizes that these quantities communicate different aspects of propulsion performance.

### Stage 4 — Mathematical Optimization and Trade Studies

The numerical investigations examine the distinction between individual operating-point solutions and fixed-geometry engineering objectives.

The results illustrate the dependence of mathematical solutions on prescribed operating conditions, objective functions, and numerical constraints.

### Stage 5 — Sensitivity Analysis

The sensitivity investigations examine the dependence of computational predictions on alternative altitude-weighting assumptions and prescribed chamber conditions.

These studies support a more complete interpretation of the computational findings by identifying the influence of assumptions rather than treating a single numerical result as universally applicable.

### Stage 6 — Computational Verification

The verification records assess whether the implemented computational solutions satisfy the governing mathematical relationships and prescribed numerical acceptance conditions.

The results support the distinction between computational consistency and physical validation.

## 5. Engineering Interpretation

The engineering results should be interpreted collectively rather than as isolated numerical findings.

### Thermodynamic Model Dependence

Differences between the ideal-gas and Cantera formulations reflect differences in the underlying thermodynamic representations.

The comparative results demonstrate the importance of considering model assumptions when interpreting calculated engineering quantities.

Neither formulation is independently established as experimentally representative of an actual propulsion system.

### Objective-Function Dependence

The mathematical investigations demonstrate that a preferred numerical solution is conditional on the selected objective function and prescribed constraints.

The results should not be interpreted as establishing a universally optimal physical configuration.

### Environmental Dependence

The altitude-dependent results illustrate the relationship between environmental boundary conditions and theoretical performance.

The atmospheric conditions represent prescribed analytical operating points rather than a dynamically simulated flight trajectory.

### Sensitivity to Assumptions

The sensitivity studies demonstrate the importance of evaluating how computational findings depend on selected model parameters and analytical assumptions.

Alternative weighting scenarios are illustrative engineering cases rather than experimentally established mission requirements.

### Numerical and Physical Consistency

The verification records support the internal consistency of the mathematical implementation.

However, numerical convergence and satisfaction of conservation relationships do not independently establish the validity of neglected physical phenomena.

## 6. Results Traceability

The repository maintains a documented relationship between the original engineering research, computational implementation, generated results, and final technical communication materials.

| Research Component | Supporting Repository Resource |
|---|---|
| Project definition and analytical objectives | [Engineering Documentation](../documentation/) |
| Governing theory and preliminary calculations | [Engineering Documentation](../documentation/) |
| Computational implementation | [Python Source Code](../src/) |
| Graphical results | [Engineering Figures](figures/) |
| Consolidated numerical findings | [Numerical Results](tables/) |
| Numerical consistency assessment | [Verification Records](verification/) |
| Comprehensive engineering interpretation | [Final Technical Report](../documentation/Carruthers_MAE417_ComputerProject_FinalReport.docx) |
| Technical communication | [Technical Presentation](../presentation/) |

This organization supports traceability from the original theoretical development to the documented computational conclusions.

## 7. Results Preservation and Reproducibility

The original engineering figures, numerical results, and verification records are preserved as documentation of the completed academic investigation.

The graphical results are retained in PNG format, while the numerical results and verification records are retained in plain-text format.

The original Python scripts associated with the computational investigation are available in the source code directory.

The preserved results represent the outputs recorded during the original academic investigation. They should not be interpreted as evidence that every result has been independently regenerated in a separate software environment.

Full computational reproducibility depends on the original model assumptions, software dependencies, thermodynamic data, numerical methods, and execution environment.

## 8. Modeling Limitations

The engineering results are subject to the assumptions and limitations of the underlying computational formulations.

Principal limitations include:

- Steady-state flow assumptions.
- One-dimensional flow representation.
- Adiabatic and isentropic expansion.
- Prescribed chamber conditions.
- Simplified working-fluid composition.
- Frozen-composition thermodynamic modeling.
- Absence of multidimensional flow effects.
- Absence of experimental validation.
- Absence of trajectory-based performance analysis.

The results do not account for all physical phenomena associated with actual propulsion hardware, including viscous effects, internal shocks, flow separation, structural loading, thermal management, and manufacturing constraints.

Consequently, the results represent an idealized academic computational investigation rather than validated hardware performance.

## 9. Demonstrated Engineering Competencies

| Competency | Demonstrated Application |
|---|---|
| Engineering Data Analysis | Interpretation of computational relationships and comparative numerical results |
| Scientific Visualization | Development of 22 engineering figures |
| Applied Thermodynamics | Interpretation of constant-property and temperature-dependent model predictions |
| Computational Engineering | Integration of environmental and thermodynamic computational models |
| Numerical Analysis | Interpretation of numerical solutions, constraints, and residuals |
| Engineering Trade Studies | Comparative assessment of alternative theoretical configurations |
| Sensitivity Analysis | Evaluation of dependence on prescribed model parameters |
| Computational Verification | Documentation of conservation-based and numerical consistency assessments |
| Engineering Judgment | Recognition of modeling assumptions and physical limitations |
| Technical Documentation | Organization and preservation of traceable engineering results |

## 10. Related Repository Resources

- [Main Project Overview](../README.md)
- [Engineering Documentation](../documentation/)
- [Computational Source Code](../src/)
- [Technical Presentation](../presentation/)

## Authorship

All original engineering results were generated by Addisyn Carruthers as part of MAE 417 – Propulsion Systems at Old Dominion University.

The preserved results document the computational analysis, numerical investigations, engineering interpretation, and verification activities associated with the original academic project.
