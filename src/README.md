# Computational Source Code

## Overview

This directory contains all 19 original Python scripts developed for the MAE 417 Rocket Nozzle Optimization project at Old Dominion University.

The computational investigation integrates atmospheric modeling, applied thermodynamics, compressible-flow theory, scientific programming, numerical analysis, computational verification, and engineering data visualization.

The source code preserves the original academic implementation and documents the progression from foundational mathematical models through comparative engineering investigations and final results reporting.

## Computational Tools

| Tool | Application |
|---|---|
| Python | Computational model development and scientific programming |
| NumPy | Numerical arrays, mathematical operations, and statistical calculations |
| SciPy | Numerical root finding and bounded scalar optimization |
| Cantera | Temperature-dependent thermodynamic property evaluation |
| Matplotlib | Engineering data visualization |
| Visual Studio Code | Original development environment |

## Source Code Organization

The 19 scripts are classified according to their principal engineering functions.

| Classification | Number of Scripts |
|---|---:|
| Foundational computational models | 4 |
| Comparative performance analysis | 2 |
| Optimization and engineering trade studies | 4 |
| Sensitivity analysis | 3 |
| Computational verification | 4 |
| Comparative optimized-model assessment | 1 |
| Final results consolidation | 1 |
| **Total** | **19** |

## 1. Foundational Computational Models

### 1.1 Atmospheric Model

**Source file:** [atmosphere.py](atmosphere.py)

Develops a computational representation of atmospheric temperature and pressure using standard-atmosphere relationships.

The implementation distinguishes geometric altitude from geopotential altitude and incorporates atmospheric layers characterized by different temperature lapse rates.

Principal computational features include:

- Geometric-to-geopotential altitude conversion.
- Piecewise atmospheric temperature modeling.
- Pressure calculations for isothermal and non-isothermal atmospheric layers.
- Continuity of pressure across atmospheric layer boundaries.
- Input-domain validation and exception handling.

The atmospheric model supplies environmental boundary conditions to the subsequent engineering investigations.

The reusable function `atmospheric_conditions()` separates atmospheric property evaluation from the individual propulsion analysis scripts.

### 1.2 Calorically Perfect Ideal-Gas Model

**Source file:** [nozzle_ideal.py](nozzle_ideal.py)

Implements the constant-property thermodynamic formulation used as the analytical reference model.

The script incorporates classical compressible-flow relationships under steady, one-dimensional, isentropic assumptions.

Principal computational features include:

- Area–Mach number relationships.
- Supersonic solution-branch selection.
- Analytical choked-flow calculations.
- Isentropic thermodynamic state relationships.
- Evaluation of nozzle exit properties.
- Input validation and reusable function development.

The formulation uses constant thermodynamic properties and provides a reference against which the temperature-dependent Cantera formulation can be compared.

### 1.3 Cantera Thermodynamic Model

**Source file:** [nozzle_cantera.py](nozzle_cantera.py)

Develops a temperature-dependent thermodynamic representation using the Cantera scientific computing library.

Unlike the calorically perfect formulation, this implementation evaluates thermodynamic properties as functions of the gas state.

The model incorporates a prescribed frozen-composition ideal-gas mixture using thermodynamic data from the GRI-Mech mechanism.

Principal computational features include:

- Cantera gas-state initialization.
- Preservation of prescribed species composition.
- Evaluation of specific enthalpy and entropy.
- Isentropic thermodynamic state calculations.
- Conservation-based flow-state evaluation.
- Numerical root finding.
- Calculation of temperature-dependent thermodynamic properties.

The use of Cantera does not imply that chemical equilibrium combustion or finite-rate chemical kinetics are modeled.

The implementation represents an idealized thermodynamic investigation rather than a multidimensional computational fluid dynamics simulation.

### 1.4 Cantera Parametric Investigation

**Source file:** [nozzle_cantera_sweep.py](nozzle_cantera_sweep.py)

Extends the foundational Cantera implementation into a reusable computational framework for parametric analysis.

The script evaluates the relationships between geometric parameters, thermodynamic exit conditions, and theoretical propulsion performance.

Principal computational features include:

- Reusable computational function development.
- Numerical evaluation of multiple geometric configurations.
- Collection of thermodynamic and performance quantities.
- Structured dictionary-based result storage.
- Tabulated numerical output.
- Scientific data visualization.

The script provides a shared computational foundation for subsequent comparative and optimization investigations.

## 2. Comparative Performance Analysis

### 2.1 Baseline Propulsion Performance

**Source file:** [propulsion_performance.py](propulsion_performance.py)

Establishes a comparative assessment of the ideal-gas and Cantera thermodynamic formulations under common reference conditions.

The implementation distinguishes momentum and pressure contributions to theoretical thrust and evaluates specific impulse as a separate performance quantity.

Principal engineering contributions include:

- Consistent comparison of two thermodynamic formulations.
- Separation of thermodynamic state calculations from performance calculations.
- Evaluation of differences between predicted performance quantities.
- Interpretation of the influence of thermodynamic modeling assumptions.

The script demonstrates that agreement in qualitative physical behavior does not necessarily imply quantitative equivalence between computational models.

### 2.2 Altitude-Dependent Performance

**Source file:** [altitude_performance.py](altitude_performance.py)

Investigates the influence of atmospheric conditions on the theoretical performance of the two computational formulations.

The analysis maintains fixed chamber conditions and nozzle geometry while varying the environmental boundary condition.

Principal computational features include:

- Integration of atmospheric and thermodynamic models.
- Numerical evaluation across a prescribed altitude domain.
- Comparative thrust and specific-impulse calculations.
- Conversion of accumulated results into NumPy arrays.
- Representative numerical reporting.
- Comparative engineering visualization.

The investigation isolates the influence of ambient pressure within the assumptions of the implemented models.

## 3. Optimization and Engineering Trade Studies

### 3.1 Sea-Level Optimization

**Source file:** [optimize_nozzle.py](optimize_nozzle.py)

Investigates the relationship between a defined mathematical performance objective and the corresponding constrained numerical solution.

The implementation incorporates bounded scalar optimization, an independent physical-consistency check, and comparison with the reference configuration.

The script demonstrates the importance of explicitly defining an objective function and assessing the physical significance of a numerical optimum.

### 3.2 Altitude-Dependent Optimization

**Source file:** [optimize_altitude.py](optimize_altitude.py)

Examines how the preferred mathematical solution changes with the prescribed atmospheric operating condition.

The investigation evaluates separate operating points and records the corresponding numerical results.

Principal engineering contributions include:

- Integration of atmospheric boundary conditions.
- Repeated numerical optimization.
- Evaluation of constrained mathematical solutions.
- Comparative visualization of altitude-dependent results.
- Assessment of numerical consistency.

The analysis represents separate theoretical operating conditions rather than the behavior of a physically implemented variable-geometry nozzle or a simulated flight trajectory.

### 3.3 Fixed-Geometry Trade Study

**Source file:** [fixed_nozzle_trade_study.py](fixed_nozzle_trade_study.py)

Conducts a comparative engineering assessment of predefined fixed-geometry configurations.

The investigation evaluates each configuration across a common set of atmospheric operating conditions.

Principal computational features include:

- Structured comparison of discrete design alternatives.
- Repeated evaluation of environmental conditions.
- Calculation of aggregate performance quantities.
- Dictionary-based organization of comparative results.
- Numerical reporting and engineering visualization.

The trade study demonstrates the distinction between selecting a design from predefined alternatives and conducting continuous mathematical optimization.

### 3.4 Continuous Fixed-Geometry Investigation

**Source file:** [optimize_fixed_nozzle.py](optimize_fixed_nozzle.py)

Extends the discrete fixed-geometry trade study into a continuous constrained numerical investigation.

The implementation evaluates an aggregate performance objective across the prescribed operating conditions and compares the resulting mathematical solution with reference configurations.

Principal engineering contributions include:

- Continuous objective-function evaluation.
- Bounded scalar optimization.
- Baseline and candidate-design comparisons.
- Assessment of numerical convergence.
- Visualization of objective-function behavior.
- Numerical consistency assertions.

The analysis illustrates that an engineering optimum is conditional on the objective function, constraints, operating assumptions, and computational formulation.

## 4. Sensitivity Analysis

### 4.1 Altitude-Weighting Sensitivity

**Source file:** [nozzle_sensitivity.py](nozzle_sensitivity.py)

Investigates the dependence of the mathematical design objective on alternative operating-condition weighting assumptions.

The implementation considers equal weighting, low-altitude emphasis, and high-altitude emphasis as illustrative analytical scenarios.

Principal computational features include:

- Construction and normalization of weighting arrays.
- Evaluation of alternative objective-function formulations.
- Comparative numerical analysis.
- Visualization of sensitivity to weighting assumptions.
- Numerical consistency assertions.

The weighting scenarios are illustrative academic assumptions and do not represent a validated mission profile or measured flight trajectory.

### 4.2 Chamber-Pressure Sensitivity

**Source file:** [chamber_pressure_sensitivity.py](chamber_pressure_sensitivity.py)

Investigates the influence of chamber pressure on the predicted thermodynamic and performance quantities while maintaining the other prescribed baseline conditions.

The script contains a dedicated Cantera-based computational formulation and evaluates a series of pressure conditions.

Principal computational features include:

- Controlled variation of an independent model parameter.
- Repeated thermodynamic state evaluation.
- Conservation-based numerical calculations.
- Collection of comparative performance quantities.
- Numerical tabulation and visualization.
- Assertions assessing expected computational trends.

The investigation represents sensitivity within an idealized mathematical formulation rather than experimentally measured engine behavior.

### 4.3 Chamber-Temperature Sensitivity

**Source file:** [chamber_temperature_sensitivity.py](chamber_temperature_sensitivity.py)

Examines the influence of chamber temperature on the predicted thermodynamic and performance quantities.

The analysis maintains the remaining prescribed baseline conditions to isolate the influence of the investigated parameter.

Principal computational features include:

- Temperature-dependent thermodynamic property evaluation.
- Controlled parametric variation.
- Repeated numerical state calculations.
- Comparative performance reporting.
- Baseline consistency checks.
- Positive-value assertions for calculated performance quantities.

Interpretation of the results requires consideration of the applicable temperature ranges and limitations of the underlying thermodynamic property data.

## 5. Computational Verification

### 5.1 Atmospheric Model Verification

**Source file:** [verify_atmosphere.py](verify_atmosphere.py)

Evaluates the atmospheric model against reference sea-level conditions and basic physical-consistency requirements.

The implemented verification checks include:

- Sea-level atmospheric pressure.
- Sea-level atmospheric temperature.
- Positive atmospheric pressure throughout the investigated domain.
- Monotonically decreasing pressure with increasing altitude.

The script also generates atmospheric pressure and temperature visualizations.

Python assertions provide explicit checks of the implemented acceptance conditions.

### 5.2 Thermodynamic Model Verification

**Source file:** [verify_nozzle.py](verify_nozzle.py)

Evaluates the internal consistency of the Cantera thermodynamic formulation through conservation-based and numerical checks.

The implemented verification categories include:

- Conservation of mass.
- Conservation of energy.
- Isentropic consistency.
- Sonic-condition residual assessment.
- Mass-flux residual assessment.

The script calculates absolute and relative errors where applicable and compares them against prescribed numerical tolerances.

Verification results are communicated through explicit PASS and FAIL reporting.

These checks assess whether the numerical implementation satisfies the mathematical relationships imposed by the model. They do not independently validate the physical assumptions.

### 5.3 Optimization Verification

**Source file:** [verify_nozzle_optimization.py](verify_nozzle_optimization.py)

Provides an independent physical-consistency assessment of the altitude-dependent numerical investigation.

The script distinguishes solutions satisfying the prescribed pressure relationship from solutions governed by the permitted numerical boundaries.

Principal verification features include:

- Independent numerical root finding.
- Evaluation of boundary conditions.
- Classification of interior and constraint-limited solutions.
- Calculation of pressure residuals.
- Assertion-based assessment of matched solutions.
- Visualization of verification results.

The distinction between an interior solution and an active numerical constraint is important when interpreting the mathematical results.

### 5.4 Baseline Model Consistency

**Source file:** [verify_pressure_baseline.py](verify_pressure_baseline.py)

Compares the original Cantera computational formulation with the separate formulation developed for chamber-pressure sensitivity analysis.

Both implementations are evaluated under identical reference conditions.

The script reports differences in:

- Theoretical thrust.
- Specific impulse.
- Mass flow rate.

This comparison assesses consistency between separate implementations of related thermodynamic relationships.

The script reports numerical differences rather than applying an explicit automated acceptance tolerance.

## 6. Comparative Optimized-Model Assessment

### 6.1 Ideal-Gas and Cantera Comparison

**Source file:** [compare_optimized_nozzles.py](compare_optimized_nozzles.py)

Extends the comparison of the ideal-gas and Cantera formulations to their respective mathematical optimization results.

The investigation evaluates each formulation independently and compares the resulting thermodynamic and performance quantities.

Principal computational features include:

- Independent numerical evaluation of two mathematical formulations.
- Consistent comparative reporting.
- Independent physical-consistency checks.
- Comparative engineering visualization.
- Interpretation of thermodynamic-model dependence.

The investigation demonstrates that the selected thermodynamic representation influences both predicted performance and the associated mathematical design result.

## 7. Final Results Consolidation

### 7.1 Final Engineering Results Summary

**Source file:** [final_results_summary.py](final_results_summary.py)

Consolidates previously obtained engineering results into a structured numerical reporting format.

The script organizes recorded results from the baseline comparison, optimization investigations, fixed-geometry assessment, and sensitivity studies.

Principal computational features include:

- Dictionary-based organization of recorded numerical results.
- NumPy array representation of sensitivity data.
- Formatted engineering output.
- Comparative percentage calculations.
- Consistency assertions applied to recorded results.

An important distinction is that this script contains previously recorded numerical values rather than dynamically rerunning every underlying computational investigation.

It therefore functions as a results-consolidation and reporting utility rather than an independent end-to-end simulation.

## 8. Numerical Methods

### Bracketed Root Finding

The computational formulations use SciPy's `brentq` numerical root-finding method to evaluate nonlinear mathematical relationships.

The method combines bracketing-based convergence with interpolation techniques.

Its implementation demonstrates the importance of selecting physically appropriate solution domains, evaluating residuals, and distinguishing mathematical roots from physically meaningful solutions.

### Bounded Scalar Optimization

The optimization scripts employ SciPy's `minimize_scalar` functionality using the bounded method.

The computational investigation demonstrates the relationship between mathematical objective functions, numerical constraints, solver convergence, and engineering interpretation.

A successful numerical convergence flag alone does not establish physical validity or practical design suitability.

### Parametric and Sensitivity Analysis

NumPy arrays and repeated computational evaluations support systematic investigations of independent model parameters.

These investigations illustrate the importance of controlled parameter variation and consistent comparison conditions when interpreting computational trends.

### Scientific Data Visualization

Matplotlib is used to communicate computational relationships through engineering figures.

The visualizations support interpretation of atmospheric behavior, comparative model predictions, parametric trends, mathematical objective functions, and numerical verification.

The original generated figures are preserved in the results directory.

## 9. Software Organization and Implementation

The source code incorporates several scientific programming practices:

- Reusable mathematical functions.
- Separation of atmospheric and thermodynamic calculations.
- Structured dictionary-based result storage.
- Numerical array operations.
- Formatted tabular reporting.
- Input validation and exception handling.
- Assertion-based consistency checks.
- Integration of external scientific computing libraries.

The scripts retain their original academic implementation rather than being retrospectively presented as a production-grade software package.

Some modules perform calculations, print numerical output, or display figures when imported. Consequently, importing a computational function may also initiate the associated module's original analysis.

This behavior reflects the original research-script organization.

Potential software-development improvements include separating reusable computational functions from executable analysis routines, centralizing shared configuration parameters, and developing a dedicated automated testing framework.

## 10. Software Dependencies

The original scripts import the following external Python libraries:

- NumPy
- SciPy
- Matplotlib
- Cantera

The original virtual environment is not included in the public repository.

Exact dependency versions have not been established within this documentation. A reproducibility assessment is required before claiming compatibility with a specific Python environment or library version.

The scripts are preserved together in this directory to maintain their original local-module import relationships.

## 11. Computational Verification and Reproducibility

The investigation incorporates analytical consistency checks, numerical residual assessment, physical-trend assertions, and comparisons between related computational implementations.

These activities support confidence in the internal consistency of the academic computational investigation.

However, the following distinctions remain important:

- Numerical convergence does not establish physical validity.
- Conservation-based verification does not constitute experimental validation.
- Agreement between computational implementations does not establish agreement with measured hardware behavior.
- Previously recorded results are not equivalent to dynamically regenerated results.
- Reproducibility depends on the software environment and thermodynamic data used.

The original numerical verification records are available in the repository's verification directory.

## 12. Modeling Limitations

The computational investigation is subject to the assumptions of the underlying mathematical formulations.

Principal limitations include:

- Steady-state flow representation.
- One-dimensional flow modeling.
- Adiabatic and isentropic expansion.
- Prescribed thermodynamic operating conditions.
- Simplified gas composition.
- Frozen-composition thermodynamic modeling.
- Absence of multidimensional flow effects.
- Absence of experimental validation.

The source code does not constitute a flight-qualified propulsion design tool, a detailed combustion simulation, or a multidimensional computational fluid dynamics model.

The computational results should be interpreted exclusively within the scope of the documented academic investigation.

## 13. Demonstrated Engineering Competencies

| Competency | Application |
|---|---|
| Scientific Programming | Development of 19 Python computational scripts |
| Applied Thermodynamics | Constant-property and temperature-dependent thermodynamic formulations |
| Fluid Mechanics | One-dimensional compressible-flow modeling |
| Numerical Analysis | Root finding, constrained numerical analysis, and residual evaluation |
| Computational Engineering | Integration of mathematical models and environmental boundary conditions |
| Engineering Trade Studies | Structured comparison of alternative theoretical configurations |
| Sensitivity Analysis | Evaluation of model dependence on prescribed assumptions |
| Computational Verification | Conservation checks, numerical tolerances, and consistency assertions |
| Data Management | Numerical arrays, structured dictionaries, and formatted reporting |
| Scientific Visualization | Generation of engineering figures using Matplotlib |
| Engineering Judgment | Recognition of numerical constraints and physical-model limitations |
| Technical Documentation | Traceable organization of computational research materials |

## 14. Related Repository Resources

- [Engineering Documentation](../documentation/)
- [Final Technical Report](../documentation/Carruthers_MAE417_ComputerProject_FinalReport.docx)
- [Engineering Results](../results/)
- [Engineering Figures](../results/figures/)
- [Numerical Results](../results/tables/)
- [Computational Verification Records](../results/verification/)
- [Technical Presentation](../presentation/)

## Authorship

All 19 original computational scripts were developed by Addisyn Carruthers as part of MAE 417 – Propulsion Systems at Old Dominion University.

The source code is preserved as documentation of the original academic computational engineering investigation.

Third-party scientific computing libraries and thermodynamic databases retain their respective authorship and licensing terms.
