# Numerical Engineering Results

## Overview

This directory contains the original consolidated numerical results from the MAE 417 Rocket Nozzle Optimization project at Old Dominion University.

The numerical findings document the principal outcomes of the computational investigation, including comparative thermodynamic modeling, mathematical optimization, fixed-geometry trade studies, and sensitivity analysis.

The results provide quantitative supporting evidence for the engineering conclusions presented in the final technical report.

## File Inventory

| File | Description |
|---|---|
| [Final Engineering Results.txt](Final%20Engineering%20Results.txt) | Original consolidated numerical results and final results verification status |

**Associated source code:** [final_results_summary.py](../../src/final_results_summary.py)

The original plain-text results file is preserved without modification.

## 1. Baseline Nozzle Comparison

The baseline numerical results establish a common reference for comparing the calorically perfect ideal-gas and temperature-dependent Cantera thermodynamic formulations.

The recorded performance quantities include:

- Ideal-gas thrust.
- Cantera thrust.
- Ideal-gas specific impulse.
- Cantera specific impulse.

The results demonstrate that the relative performance of the two computational formulations depends on the selected performance metric.

The differences reflect the combined influence of thermodynamic property assumptions, calculated mass flow, and predicted exhaust conditions.

This comparison does not independently establish that either formulation is more representative of actual propulsion hardware.

**Associated computational source code:**

- [nozzle_ideal.py](../../src/nozzle_ideal.py)
- [nozzle_cantera.py](../../src/nozzle_cantera.py)
- [propulsion_performance.py](../../src/propulsion_performance.py)

## 2. Sea-Level Optimization

The sea-level numerical results document the mathematical solutions obtained independently for the ideal-gas and Cantera formulations.

The recorded quantities include:

- Ideal-gas mathematical optimum.
- Cantera mathematical optimum.
- Maximum theoretical thrust reported by the Cantera formulation.

The comparative findings demonstrate that thermodynamic-model selection influences both predicted performance and the corresponding mathematical solution.

The numerical results are conditional on the original model assumptions, selected objective function, environmental boundary conditions, and imposed constraints.

**Associated computational source code:**

- [optimize_nozzle.py](../../src/optimize_nozzle.py)
- [compare_optimized_nozzles.py](../../src/compare_optimized_nozzles.py)

**Associated figures:**

- [Optimized Nozzle Thrust Comparison](../figures/Optimized%20Nozzle%20Thrust%20Comparison.png)
- [Optimized Nozzle Isp Comparison](../figures/Optimized%20Nozzle%20Isp%20Comparison.png)

## 3. Fixed-Geometry Optimization

The fixed-geometry numerical results document the continuous mathematical investigation conducted following the discrete configuration trade study.

The recorded quantities include:

- Mathematical fixed-geometry solution.
- Maximum mean theoretical thrust.
- Percentage improvement relative to the reference configuration.

The investigation distinguishes an aggregate engineering objective from an objective associated with a single operating condition.

The reported mean performance represents an arithmetic average across the prescribed analytical operating points rather than a time-integrated or experimentally measured mission-performance quantity.

The percentage improvement is relative to the original computational reference configuration and should not be interpreted as an experimentally demonstrated hardware improvement.

**Associated computational source code:**

- [fixed_nozzle_trade_study.py](../../src/fixed_nozzle_trade_study.py)
- [optimize_fixed_nozzle.py](../../src/optimize_fixed_nozzle.py)

**Associated figures:**

- [Fixed-Nozzle Mean Thrust Comparison](../figures/Fixed-Nozzle%20Mean%20Thrust%20Comparison.png)
- [Continuous Fixed-Nozzle Optimization](../figures/Continuous%20Fixed-Nozzle%20Optimization.png)

## 4. Altitude-Weighting Sensitivity

The altitude-weighting sensitivity results document the influence of alternative analytical weighting assumptions on the mathematical investigation.

Three scenarios were considered:

| Scenario | Analytical Description |
|---|---|
| Equal Weighting | Assigns equal significance to the prescribed operating points |
| Low-Altitude Emphasis | Assigns greater relative significance to lower-altitude operating points |
| High-Altitude Emphasis | Assigns greater relative significance to higher-altitude operating points |

The recorded results include the mathematical solution and corresponding weighted theoretical thrust for each scenario.

The investigation demonstrates that changing the relative importance assigned to operating conditions changes the mathematical objective and its associated solution.

Because the scenarios employ different weighting assumptions, their weighted performance quantities should not be interpreted as directly equivalent mission-performance measures.

The weighting scenarios are illustrative academic cases and are not derived from a validated flight trajectory.

**Associated computational source code:**

- [nozzle_sensitivity.py](../../src/nozzle_sensitivity.py)

**Associated figure:**

- [Altitude-Weighting Sensitivity](../figures/Altitude-Weighting%20Sensitivity.png)

## 5. Chamber-Pressure Sensitivity

The chamber-pressure sensitivity results document the dependence of calculated performance on controlled variation of chamber pressure.

The consolidated numerical results report the percentage change in theoretical thrust across the investigated pressure domain.

The associated computational script also evaluates specific impulse and mass flow rate.

This investigation demonstrates the importance of considering the sensitivity of computational predictions to prescribed operating conditions.

The reported percentage change represents the response of the idealized mathematical model over the selected parameter interval. It does not represent experimental measurements or establish a general performance relationship outside the investigated conditions.

**Associated computational source code:**

- [chamber_pressure_sensitivity.py](../../src/chamber_pressure_sensitivity.py)
- [verify_pressure_baseline.py](../../src/verify_pressure_baseline.py)

**Associated figure:**

- [Chamber Pressure Sensitivity](../figures/Chamber%20Pressure%20Sensitivity.png)

## 6. Chamber-Temperature Sensitivity

The chamber-temperature sensitivity results document the dependence of calculated performance on controlled variation of chamber temperature.

The consolidated numerical results report the percentage change in specific impulse across the investigated temperature domain.

The associated computational script also evaluates thrust and mass flow rate.

The investigation supports interpretation of the relationship between prescribed thermodynamic conditions and calculated performance quantities.

The reported results remain conditional on the frozen-composition assumption and the applicability of the underlying thermodynamic property data.

**Associated computational source code:**

- [chamber_temperature_sensitivity.py](../../src/chamber_temperature_sensitivity.py)

**Associated figure:**

- [Chamber Temperature Sensitivity](../figures/Chamber%20Temperature%20Sensitivity.png)

## 7. Final Results Verification

The original consolidated numerical results conclude with the following recorded status:

**FINAL RESULTS VERIFICATION: PASS**

This status documents the outcome reported during the original academic computational investigation.

The results-consolidation script incorporates consistency assertions applied to previously recorded numerical quantities.

This final reporting status should be distinguished from the more detailed conservation-based and numerical verification activities documented separately in the repository.

Additional verification activities include:

- Atmospheric reference-condition checks.
- Conservation of mass.
- Conservation of energy.
- Isentropic consistency.
- Numerical residual assessment.
- Pressure-matching consistency.
- Identification of constraint-limited mathematical solutions.
- Comparison between related computational implementations.

See the [Computational Verification Records](../verification/) for supporting verification documentation.

A recorded PASS status does not independently establish experimental validity or demonstrate that every underlying simulation has been reproduced in a separate computational environment.

## 8. Numerical Reporting Conventions

The original numerical results employ engineering units and formatted numerical output to communicate the computational findings.

| Quantity | Unit |
|---|---|
| Thrust | N |
| Specific impulse | s |
| Expansion ratio | Dimensionless |
| Chamber pressure | MPa |
| Chamber temperature | K |
| Relative performance change | % |

The displayed numerical precision reflects the formatting conventions used in the original reporting implementation.

Displayed decimal precision should not be interpreted as a measure of physical accuracy, experimental uncertainty, or confidence in the underlying modeling assumptions.

The computational investigation does not establish experimentally derived uncertainty bounds.

## 9. Results Consolidation Methodology

The associated Python reporting script organizes previously recorded numerical results using structured dictionaries and NumPy arrays.

Its principal functions include:

- Organization of baseline computational results.
- Consolidation of mathematical optimization findings.
- Storage of sensitivity-analysis data.
- Calculation of relative percentage changes.
- Formatted numerical reporting.
- Assertion-based consistency assessment.

An important distinction is that the results-consolidation script does not dynamically execute every underlying computational investigation.

Instead, it contains numerical values recorded from the original analyses and processes those values into a consolidated engineering summary.

Consequently, executing the reporting script is not equivalent to independently reproducing the complete computational investigation.

The original source scripts remain available in the repository for examination of the underlying mathematical implementations.

## 10. Engineering Interpretation

The consolidated numerical findings support several broader engineering observations.

### Performance-Metric Dependence

Thrust and specific impulse represent distinct engineering performance quantities.

A comparison based exclusively on one quantity may not communicate the complete relationship between the computational formulations.

### Thermodynamic-Model Dependence

Differences between the ideal-gas and Cantera results demonstrate the influence of thermodynamic representation on computational predictions.

Model selection should therefore be considered when interpreting numerical engineering results.

### Objective-Function Dependence

The mathematical investigations demonstrate that a preferred numerical solution depends on the definition of the objective function and the imposed constraints.

A mathematical optimum does not independently establish practical engineering suitability.

### Sensitivity to Analytical Assumptions

The sensitivity studies demonstrate that computational conclusions depend on prescribed operating conditions and weighting assumptions.

The results should therefore be interpreted within the context of the complete computational methodology rather than as isolated numerical quantities.

### Verification and Validation

Numerical consistency supports confidence in the mathematical implementation.

However, computational verification and experimental validation are distinct engineering activities.

The investigation does not include experimental measurements establishing the physical accuracy of the reported performance quantities.

## 11. Numerical Results Traceability

| Numerical Investigation | Supporting Source File |
|---|---|
| Baseline performance comparison | [propulsion_performance.py](../../src/propulsion_performance.py) |
| Sea-level optimization | [optimize_nozzle.py](../../src/optimize_nozzle.py) |
| Comparative optimized-model assessment | [compare_optimized_nozzles.py](../../src/compare_optimized_nozzles.py) |
| Discrete fixed-geometry trade study | [fixed_nozzle_trade_study.py](../../src/fixed_nozzle_trade_study.py) |
| Continuous fixed-geometry investigation | [optimize_fixed_nozzle.py](../../src/optimize_fixed_nozzle.py) |
| Altitude-weighting sensitivity | [nozzle_sensitivity.py](../../src/nozzle_sensitivity.py) |
| Chamber-pressure sensitivity | [chamber_pressure_sensitivity.py](../../src/chamber_pressure_sensitivity.py) |
| Chamber-temperature sensitivity | [chamber_temperature_sensitivity.py](../../src/chamber_temperature_sensitivity.py) |
| Baseline implementation consistency | [verify_pressure_baseline.py](../../src/verify_pressure_baseline.py) |
| Final numerical results consolidation | [final_results_summary.py](../../src/final_results_summary.py) |

This organization establishes traceability between the recorded numerical findings and the original computational implementations.

## 12. Modeling Limitations

The numerical results are subject to the assumptions and limitations of the original academic computational investigation.

Principal limitations include:

- Steady-state flow.
- One-dimensional flow representation.
- Adiabatic and isentropic expansion.
- Prescribed chamber conditions.
- Simplified working-fluid composition.
- Frozen-composition thermodynamic modeling.
- Prescribed environmental operating conditions.
- Absence of experimental validation.

The reported numerical results do not incorporate detailed multidimensional flow behavior, structural loading, thermal management, manufacturing constraints, or trajectory-based performance analysis.

The findings represent theoretical computational predictions rather than measured or flight-qualified propulsion performance.

## 13. Demonstrated Engineering Competencies

| Competency | Demonstrated Application |
|---|---|
| Quantitative Engineering Analysis | Interpretation of calculated performance quantities |
| Scientific Computing | Structured numerical calculations and reporting |
| Comparative Analysis | Assessment of differences between computational formulations |
| Numerical Methods | Interpretation of mathematical solutions and numerical constraints |
| Engineering Trade Studies | Comparison of reference and alternative theoretical configurations |
| Sensitivity Analysis | Assessment of dependence on model parameters and assumptions |
| Computational Verification | Interpretation of numerical consistency and verification status |
| Data Management | Organization of numerical results using dictionaries and arrays |
| Technical Communication | Presentation of formatted engineering results with appropriate units |
| Engineering Judgment | Distinction between numerical precision, physical accuracy, verification, and validation |

## 14. Related Repository Resources

- [Main Project Overview](../../README.md)
- [Engineering Documentation](../../documentation/)
- [Computational Source Code](../../src/)
- [Engineering Results Overview](../README.md)
- [Engineering Figures](../figures/)
- [Computational Verification Records](../verification/)
- [Technical Presentation](../../presentation/)

## Authorship

The original numerical engineering results were developed and consolidated by Addisyn Carruthers as part of MAE 417 – Propulsion Systems at Old Dominion University.

The preserved numerical results document the original academic computational investigation and its associated engineering conclusions.
