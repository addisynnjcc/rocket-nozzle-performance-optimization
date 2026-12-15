# Computational Verification

## Overview

This directory contains the original computational verification records developed for the MAE 417 Rocket Nozzle Optimization project at Old Dominion University.

The verification framework was established to assess the internal consistency of the implemented mathematical models, evaluate numerical residuals, examine conservation relationships, and assess the physical interpretation of constrained numerical solutions.

Verification represents an essential component of the computational engineering process because successful execution of a numerical model does not independently establish the correctness of its implementation.

## File Inventory

| File | Engineering Purpose |
|---|---|
| [Nozzle Model Verification.txt](Nozzle%20Model%20Verification.txt) | Original conservation-based and numerical solver verification record |
| [Optimization Verification.txt](Optimization%20Verification.txt) | Original verification record associated with the constrained mathematical investigation |

Both files are preserved in their original plain-text format.

## 1. Verification Framework

The computational verification methodology incorporates several complementary assessment categories.

| Verification Category | Purpose |
|---|---|
| Atmospheric reference conditions | Assess agreement with prescribed atmospheric reference values |
| Physical consistency | Evaluate expected mathematical and physical behavior |
| Conservation of mass | Assess continuity within the computational formulation |
| Conservation of energy | Assess consistency of the modeled energy relationships |
| Isentropic consistency | Assess preservation of the prescribed entropy condition |
| Numerical residuals | Evaluate consistency of numerical solutions with their governing relationships |
| Constraint assessment | Distinguish interior mathematical solutions from boundary-limited results |
| Cross-implementation comparison | Evaluate agreement between related computational implementations |
| Results consistency | Assess relationships among previously recorded numerical results |

The verification activities address different aspects of computational correctness and are not interchangeable with experimental validation.

## 2. Atmospheric Model Verification

**Associated source code:** [verify_atmosphere.py](../../src/verify_atmosphere.py)

The atmospheric verification script evaluates the environmental model against prescribed reference conditions and expected physical behavior.

The implemented checks include:

- Agreement with reference sea-level atmospheric pressure.
- Agreement with reference sea-level atmospheric temperature.
- Positive atmospheric pressure throughout the investigated domain.
- Monotonically decreasing atmospheric pressure with increasing altitude.

Python assertions are used to evaluate the specified acceptance conditions.

The atmospheric model also incorporates input-domain validation to prevent evaluation outside its documented altitude range.

### Supporting Figures

![Atmospheric Pressure vs. Altitude](../figures/Atmospheric%20Pressure%20vs.%20Altitude.png)

![Atmospheric Temperature vs. Altitude](../figures/Atmospheric%20Temperature%20vs.%20Altitude.png)

These figures provide graphical context for the atmospheric verification activities.

The implemented checks establish preliminary atmospheric-model consistency rather than comprehensive validation against independent atmospheric measurements.

## 3. Thermodynamic Model Verification

**Original verification record:** [Nozzle Model Verification.txt](Nozzle%20Model%20Verification.txt)

**Associated source code:** [verify_nozzle.py](../../src/verify_nozzle.py)

The thermodynamic verification script evaluates the internal consistency of the Cantera-based mathematical formulation.

The implementation is organized into four principal verification categories.

### 3.1 Conservation of Mass

The mass-conservation assessment compares the calculated mass flow quantities at two computational stations.

The script evaluates absolute and relative differences and reports the corresponding verification status.

This assessment establishes whether the numerical solution satisfies the continuity relationship imposed by the mathematical model.

### 3.2 Conservation of Energy

The energy-conservation assessment compares the prescribed stagnation energy representation with the calculated downstream energy representation.

The verification evaluates consistency between the thermodynamic and kinetic energy quantities used in the computational formulation.

Absolute and relative errors are calculated and assessed against the original numerical acceptance criterion.

Because the energy relationship is incorporated directly into the computational formulation, this assessment primarily establishes internal implementation consistency.

### 3.3 Isentropic Flow Consistency

The isentropic verification assessment compares specific entropy at the modeled computational stations.

The script reconstructs the relevant thermodynamic states using Cantera and evaluates deviations from the prescribed reference entropy.

The original Cantera gas state is restored following the entropy assessment.

This procedure demonstrates attention to thermodynamic-state management and consistency within the computational implementation.

The assessment verifies the imposed isentropic relationship; it does not establish that an actual physical flow process is reversible or adiabatic.

### 3.4 Numerical Solver Verification

The numerical solver assessment evaluates residuals associated with the nonlinear relationships implemented in the thermodynamic model.

The script distinguishes absolute residuals from normalized relative residuals and reports individual verification statuses.

The residual assessments provide evidence of numerical consistency with the mathematical relationships used by the solver.

Small numerical residuals indicate satisfaction of the implemented equations within the prescribed acceptance criteria. They do not establish the physical completeness of those equations.

## 4. Mathematical Optimization Verification

**Original verification record:** [Optimization Verification.txt](Optimization%20Verification.txt)

**Associated source code:** [verify_nozzle_optimization.py](../../src/verify_nozzle_optimization.py)

The mathematical optimization verification script provides an additional consistency assessment of the original altitude-dependent numerical investigation.

The implementation uses an alternative numerical assessment to examine the physical relationships associated with the reported mathematical solutions.

### 4.1 Independent Numerical Assessment

The verification procedure evaluates the relevant pressure relationship separately from the original objective-function optimization.

This provides an alternative mathematical basis for examining the reported computational solutions.

The assessment shares the underlying thermodynamic formulation with the original analysis and therefore represents independent numerical methodology rather than an entirely independent physical model.

### 4.2 Constraint Classification

The verification script distinguishes three solution classifications.

| Classification | Interpretation |
|---|---|
| MATCHED | The prescribed mathematical relationship is satisfied within the permitted computational domain |
| LOWER LIMIT | The reported solution is governed by the lower numerical boundary |
| UPPER LIMIT | The reported solution is governed by the upper numerical boundary |

This distinction is important because a constrained mathematical solution does not necessarily satisfy the conditions associated with an unconstrained interior solution.

The verification procedure applies its pressure-consistency assertion to solutions classified as MATCHED.

Constraint-limited results are reported separately rather than being treated automatically as numerical failures.

### 4.3 Supporting Verification Figures

![Verified Optimal Expansion Ratio vs. Altitude](../figures/Verified%20Optimal%20Expansion%20Ratio%20vs.%20Altitude.png)

![Nozzle Exit Pressure vs. Ambient Pressure](../figures/Nozzle%20Exit%20Pressure%20vs.%20Ambient%20Pressure.png)

These figures provide graphical documentation of the original numerical consistency assessment and the influence of the prescribed computational boundaries.

## 5. Cross-Implementation Verification

**Associated source code:** [verify_pressure_baseline.py](../../src/verify_pressure_baseline.py)

An additional verification activity compares the original Cantera formulation with the separate computational formulation developed for the chamber-pressure sensitivity investigation.

The comparison evaluates both implementations under identical prescribed reference conditions.

The reported comparison quantities include:

- Theoretical thrust.
- Specific impulse.
- Mass flow rate.

The script calculates differences between the corresponding computational results.

This assessment provides a means of examining consistency between related implementations and identifying potential discrepancies introduced during computational development.

The script reports numerical differences rather than applying an explicit automated acceptance threshold.

Consequently, interpretation of the comparison requires engineering judgment.

## 6. Verification Within the Analytical Scripts

In addition to the dedicated verification scripts, numerical consistency checks are incorporated into several original analysis and reporting scripts.

These checks address numerical solver success, expected computational behavior, and consistency among reported quantities.

Relevant source files include:

- [optimize_nozzle.py](../../src/optimize_nozzle.py)
- [optimize_altitude.py](../../src/optimize_altitude.py)
- [optimize_fixed_nozzle.py](../../src/optimize_fixed_nozzle.py)
- [compare_optimized_nozzles.py](../../src/compare_optimized_nozzles.py)
- [nozzle_sensitivity.py](../../src/nozzle_sensitivity.py)
- [chamber_pressure_sensitivity.py](../../src/chamber_pressure_sensitivity.py)
- [chamber_temperature_sensitivity.py](../../src/chamber_temperature_sensitivity.py)
- [final_results_summary.py](../../src/final_results_summary.py)

The implementation employs a combination of Python assertions, conditional verification statements, exception handling, and formatted numerical reporting.

These mechanisms serve different purposes and should not be interpreted as equivalent forms of automated testing.

## 7. Numerical Acceptance Criteria

The original verification scripts establish numerical acceptance criteria appropriate to the quantities being assessed.

The criteria include:

- Absolute differences for quantities evaluated in physical units.
- Relative differences for normalized comparisons.
- Numerical residual tolerances.
- Reference-condition consistency checks.
- Positivity and monotonicity assertions.
- Numerical solver success checks.
- Conditional assessment of constrained mathematical solutions.

The original numerical thresholds and recorded residual values are retained in the associated source code and verification records.

Numerical tolerances define acceptance within the implemented mathematical framework. They do not represent experimentally established measurement uncertainty or guaranteed physical accuracy.

## 8. Verification Reporting

The original computational implementation uses several verification reporting mechanisms.

| Reporting Mechanism | Function |
|---|---|
| Python assertions | Enforce specified numerical or physical-consistency conditions |
| Conditional PASS/FAIL statements | Communicate whether a prescribed criterion is satisfied |
| Numerical residual reporting | Quantify deviations from implemented mathematical relationships |
| Exception handling | Identify unsuccessful numerical operations or invalid inputs |
| Solver status reporting | Communicate numerical convergence information |
| Constraint classifications | Identify the influence of imposed mathematical boundaries |
| Comparative numerical tables | Communicate differences between computational implementations |

A printed PASS statement and an executable assertion serve different software-testing functions.

Several original verification checks communicate their outcomes through printed status messages without necessarily terminating execution when a criterion is not satisfied.

The original implementation is preserved as an academic computational verification framework rather than retrospectively presented as a comprehensive automated testing suite.

## 9. Final Results Consistency

**Associated source code:** [final_results_summary.py](../../src/final_results_summary.py)

**Associated numerical record:** [Final Engineering Results.txt](../tables/Final%20Engineering%20Results.txt)

The final results-consolidation script includes consistency checks applied to previously recorded numerical results.

The associated reporting record communicates the final verification status established during the original academic investigation.

Because the reporting script contains previously recorded numerical quantities, its verification checks do not independently regenerate or validate every underlying computational result.

The final results consistency assessment complements, rather than replaces, the dedicated atmospheric, thermodynamic, and numerical verification activities.

## 10. Verification and Validation

A fundamental distinction exists between computational verification and physical validation.

| Engineering Activity | Principal Question | Project Scope |
|---|---|---|
| Computational verification | Are the implemented mathematical relationships being solved consistently? | Addressed through numerical and conservation-based checks |
| Physical validation | Does the computational model accurately represent measured physical behavior? | Experimental validation was not performed |
| Engineering qualification | Does the system satisfy applicable operational and safety requirements? | Outside the project scope |

The verification activities support confidence in the internal consistency of the original computational implementation.

However, the project does not include experimental measurements, hardware testing, or independent physical validation.

The recorded verification outcomes should therefore be interpreted exclusively within the scope of the documented academic mathematical models.

## 11. Verification Traceability

| Verification Activity | Associated Source Code |
|---|---|
| Atmospheric reference conditions and physical trends | [verify_atmosphere.py](../../src/verify_atmosphere.py) |
| Conservation of mass | [verify_nozzle.py](../../src/verify_nozzle.py) |
| Conservation of energy | [verify_nozzle.py](../../src/verify_nozzle.py) |
| Isentropic consistency | [verify_nozzle.py](../../src/verify_nozzle.py) |
| Numerical solver residuals | [verify_nozzle.py](../../src/verify_nozzle.py) |
| Constrained numerical solution assessment | [verify_nozzle_optimization.py](../../src/verify_nozzle_optimization.py) |
| Cross-implementation consistency | [verify_pressure_baseline.py](../../src/verify_pressure_baseline.py) |
| Consolidated results consistency | [final_results_summary.py](../../src/final_results_summary.py) |

The verification traceability framework establishes a documented relationship between the original computational implementation, numerical assessment procedures, recorded results, and engineering conclusions.

## 12. Verification Limitations

The original verification framework is subject to several limitations.

- Conservation-based checks assess relationships already imposed by the mathematical formulation.
- Numerical convergence does not establish physical-model validity.
- Agreement between related implementations does not establish experimental accuracy.
- The atmospheric checks provide preliminary consistency assessment rather than exhaustive atmospheric validation.
- The final reporting script checks previously recorded quantities rather than dynamically reproducing the complete investigation.
- The original scripts do not constitute a comprehensive automated regression-testing framework.
- Experimental uncertainty and physical-model discrepancy have not been quantified.

These limitations are important when interpreting the recorded verification outcomes and assessing the appropriate application of the computational results.

## 13. Potential Future Improvements

Potential improvements to the computational verification framework include:

- Separation of reusable model functions from executable verification routines.
- Development of a dedicated automated testing directory.
- Centralization of numerical acceptance criteria.
- Automated regression testing against preserved reference results.
- Documentation of exact software dependency versions.
- Improved separation of numerical verification and results reporting.
- Automated generation of structured verification summaries.
- Documentation of software-environment reproducibility.

These improvements represent potential future software-development activities and are not presented as completed components of the original academic investigation.

## 14. Demonstrated Engineering Competencies

| Competency | Demonstrated Application |
|---|---|
| Computational Verification | Development of dedicated numerical consistency assessments |
| Conservation Principles | Assessment of mass and energy relationships |
| Applied Thermodynamics | Evaluation of thermodynamic-state and entropy consistency |
| Numerical Analysis | Interpretation of absolute and relative residuals |
| Scientific Programming | Assertions, conditional logic, and exception handling |
| Software Testing | Development of explicit computational acceptance checks |
| Engineering Judgment | Interpretation of constrained mathematical solutions |
| Model Assessment | Comparison between related computational implementations |
| Quality Assurance | Preservation of original verification records |
| Technical Documentation | Traceability between mathematical models, verification procedures, and recorded outcomes |

## 15. Related Repository Resources

- [Main Project Overview](../../README.md)
- [Engineering Documentation](../../documentation/)
- [Computational Source Code](../../src/)
- [Engineering Results Overview](../README.md)
- [Engineering Figures](../figures/)
- [Numerical Results](../tables/)
- [Technical Presentation](../../presentation/)

## Authorship

The original computational verification procedures and associated numerical records were developed by Addisyn Carruthers as part of MAE 417 – Propulsion Systems at Old Dominion University.

The verification materials are preserved as documentation of the original academic computational engineering investigation, its numerical consistency assessments, and its associated modeling limitations.
