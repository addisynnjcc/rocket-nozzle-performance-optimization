# Engineering Figures

## Overview

This directory contains all 22 original engineering figures developed for the MAE 417 Rocket Nozzle Optimization project at Old Dominion University.

The visualizations document the computational investigation from foundational atmospheric and thermodynamic modeling through comparative performance analysis, mathematical optimization, engineering trade studies, sensitivity analysis, and numerical verification.

All figures were developed using Python and Matplotlib and are preserved in their original PNG format.

## Figure Inventory

| Analytical Category | Figures |
|---|---:|
| Atmospheric modeling | 2 |
| Fundamental nozzle relationships | 2 |
| Baseline performance analysis | 4 |
| Comparative optimized-model assessment | 2 |
| Altitude-dependent optimization | 3 |
| Fixed-geometry investigations | 4 |
| Sensitivity analysis | 3 |
| Computational verification | 2 |
| **Total** | **22** |

---

## 1. Atmospheric Modeling

The atmospheric figures establish the environmental boundary conditions used throughout the computational investigation.

### Figure 1 — Atmospheric Pressure vs. Altitude

![Atmospheric Pressure vs. Altitude](Atmospheric%20Pressure%20vs.%20Altitude.png)

**Associated source code:** [atmosphere.py](../../src/atmosphere.py), [verify_atmosphere.py](../../src/verify_atmosphere.py)

**Engineering purpose:** Characterize the atmospheric pressure relationship used as an environmental boundary condition.

**Analytical significance:** The visualization supports assessment of the expected atmospheric pressure behavior and provides context for interpreting the subsequent altitude-dependent computational results.

The atmospheric verification script evaluates reference sea-level conditions, pressure positivity, and monotonically decreasing pressure.

### Figure 2 — Atmospheric Temperature vs. Altitude

![Atmospheric Temperature vs. Altitude](Atmospheric%20Temperature%20vs.%20Altitude.png)

**Associated source code:** [atmosphere.py](../../src/atmosphere.py), [verify_atmosphere.py](../../src/verify_atmosphere.py)

**Engineering purpose:** Document the atmospheric temperature representation across the investigated altitude domain.

**Analytical significance:** The figure illustrates the piecewise nature of standard-atmosphere temperature modeling and the distinction between atmospheric layers characterized by different temperature lapse rates.

Together, Figures 1 and 2 establish the environmental modeling foundation of the investigation.

---

## 2. Fundamental Nozzle Relationships

These figures document the fundamental compressible-flow relationships evaluated within the computational framework.

### Figure 3 — Exit Mach Number vs. Expansion Ratio

![Exit Mach Number vs. Expansion Ratio](Exit%20Mach%20Number%20vs.%20Expansion%20Ratio.png)

**Associated source code:** [nozzle_cantera_sweep.py](../../src/nozzle_cantera_sweep.py)

**Engineering purpose:** Visualize the relationship between the geometric parameter and the calculated exit Mach number.

**Analytical significance:** The figure documents the behavior of the numerical compressible-flow formulation and supports interpretation of the selected supersonic solution branch.

The results remain conditional on the one-dimensional, isentropic assumptions of the computational model.

### Figure 4 — Exit Pressure vs. Expansion Ratio

![Exit Pressure vs. Expansion Ratio](Exit%20Pressure%20vs.%20Expansion%20Ratio.png)

**Associated source code:** [nozzle_cantera_sweep.py](../../src/nozzle_cantera_sweep.py)

**Engineering purpose:** Document the relationship between the geometric parameter and the calculated thermodynamic exit pressure.

**Analytical significance:** The visualization provides context for interpreting the pressure relationships examined throughout the subsequent computational investigations.

The calculated quantities represent idealized thermodynamic states rather than measured internal flow conditions.

---

## 3. Baseline Performance Analysis

The baseline performance figures establish reference computational relationships and provide context for comparing the two thermodynamic formulations.

### Figure 5 — Sea-Level Thrust vs. Expansion Ratio

![Sea-Level Thrust vs. Expansion Ratio](Sea-Level%20Thrust%20vs.%20Expansion%20Ratio.png)

**Associated source code:** [nozzle_cantera_sweep.py](../../src/nozzle_cantera_sweep.py)

**Engineering purpose:** Document the theoretical thrust relationship evaluated under the prescribed sea-level boundary condition.

**Analytical significance:** The figure illustrates the behavior of the selected performance quantity across the investigated parameter domain.

The visualization supports interpretation of the numerical investigation within its stated mathematical assumptions.

### Figure 6 — Sea-Level Specific Impulse vs. Expansion Ratio

![Sea-Level Specific Impulse vs. Expansion Ratio](Sea-Level%20Specific%20Impulse%20vs.%20Expansion%20Ratio.png)

**Associated source code:** [nozzle_cantera_sweep.py](../../src/nozzle_cantera_sweep.py)

**Engineering purpose:** Document the calculated specific-impulse relationship under the prescribed sea-level conditions.

**Analytical significance:** The figure complements the thrust visualization by presenting a distinct propulsion performance quantity.

The paired figures demonstrate the importance of distinguishing performance metrics when interpreting computational engineering results.

### Figure 7 — Rocket Nozzle Thrust vs. Altitude

![Rocket Nozzle Thrust vs. Altitude](Rocket%20Nozzle%20Thrust%20vs.%20Altitude.png)

**Associated source code:** [altitude_performance.py](../../src/altitude_performance.py)

**Engineering purpose:** Compare the altitude-dependent thrust predictions of the ideal-gas and Cantera thermodynamic formulations.

**Analytical significance:** The visualization documents the influence of the prescribed environmental boundary condition while maintaining the original fixed-geometry and chamber-condition assumptions.

Differences between the computational predictions must be interpreted in the context of the respective thermodynamic formulations.

### Figure 8 — Rocket Nozzle Specific Impulse vs. Altitude

![Rocket Nozzle Specific Impulse vs. Altitude](Rocket%20Nozzle%20Specific%20Impulse%20vs.%20Altitude.png)

**Associated source code:** [altitude_performance.py](../../src/altitude_performance.py)

**Engineering purpose:** Compare the altitude-dependent specific-impulse predictions of the two thermodynamic formulations.

**Analytical significance:** The figure provides a complementary assessment of the computational performance quantities and supports interpretation of thermodynamic-model dependence.

Figures 7 and 8 represent prescribed atmospheric operating conditions rather than a dynamically simulated flight trajectory.

---

## 4. Comparative Optimized-Model Assessment

These figures document the comparison between the ideal-gas and Cantera formulations within the mathematical optimization investigation.

### Figure 9 — Optimized Nozzle Thrust Comparison

![Optimized Nozzle Thrust Comparison](Optimized%20Nozzle%20Thrust%20Comparison.png)

**Associated source code:** [compare_optimized_nozzles.py](../../src/compare_optimized_nozzles.py)

**Engineering purpose:** Present the comparative thrust results associated with the two computational thermodynamic formulations.

**Analytical significance:** The figure supports assessment of the influence of thermodynamic-model selection on the reported numerical results.

The comparison remains conditional on the respective model assumptions and prescribed computational constraints.

### Figure 10 — Optimized Nozzle Specific Impulse Comparison

![Optimized Nozzle Isp Comparison](Optimized%20Nozzle%20Isp%20Comparison.png)

**Associated source code:** [compare_optimized_nozzles.py](../../src/compare_optimized_nozzles.py)

**Engineering purpose:** Present the corresponding specific-impulse comparison between the two computational formulations.

**Analytical significance:** The visualization complements the thrust comparison and demonstrates the importance of evaluating multiple engineering quantities when interpreting numerical findings.

Neither computational formulation is independently established as experimentally representative of actual propulsion hardware.

---

## 5. Altitude-Dependent Optimization

These figures document the mathematical investigation of separate atmospheric operating conditions.

### Figure 11 — Optimal Nozzle Expansion Ratio vs. Altitude

![Optimal Nozzle Expansion Ratio vs. Altitude](Optimal%20Nozzle%20Expansion%20Ratio%20vs.%20Altitude.png)

**Associated source code:** [optimize_altitude.py](../../src/optimize_altitude.py)

**Engineering purpose:** Document the altitude-dependent mathematical solutions obtained during the original constrained computational investigation.

**Analytical significance:** The figure illustrates the dependence of numerical results on prescribed environmental conditions and imposed mathematical constraints.

The visualization does not represent a physically implemented variable-geometry system.

### Figure 12 — Maximum Nozzle Thrust vs. Altitude

![Maximum Nozzle Thrust vs. Altitude](Maximum%20Nozzle%20Thrust%20vs.%20Altitude.png)

**Associated source code:** [optimize_altitude.py](../../src/optimize_altitude.py)

**Engineering purpose:** Present the calculated objective-function results associated with the investigated atmospheric operating points.

**Analytical significance:** The figure documents the numerical outcomes of the original mathematical investigation.

The reported quantities are theoretical model predictions and should not be interpreted as experimentally validated performance limits.

### Figure 13 — Optimized Specific Impulse vs. Altitude

![Optimized Specific Impulse vs. Altitude](Optimized%20Specific%20Impulse%20vs.%20Altitude.png)

**Associated source code:** [optimize_altitude.py](../../src/optimize_altitude.py)

**Engineering purpose:** Document the corresponding specific-impulse results from the altitude-dependent mathematical investigation.

**Analytical significance:** The figure provides an additional performance perspective and supports interpretation of the relationship between the selected objective function and other calculated engineering quantities.

---

## 6. Fixed-Geometry Investigations

The fixed-geometry figures document the distinction between discrete engineering trade studies and continuous mathematical analysis.

### Figure 14 — Fixed-Nozzle Thrust vs. Altitude

![Fixed-Nozzle Thrust vs. Altitude](Fixed-Nozzle%20Thrust%20vs.%20Altitude.png)

**Associated source code:** [fixed_nozzle_trade_study.py](../../src/fixed_nozzle_trade_study.py)

**Engineering purpose:** Present the comparative theoretical thrust results for the predefined fixed-geometry configurations.

**Analytical significance:** The figure supports a structured comparison of alternative configurations under common analytical operating conditions.

The comparison illustrates the importance of evaluating engineering alternatives across a consistent operating domain.

### Figure 15 — Fixed-Nozzle Specific Impulse vs. Altitude

![Fixed-Nozzle Isp vs. Altitude](Fixed-Nozzle%20Isp%20vs.%20Altitude.png)

**Associated source code:** [fixed_nozzle_trade_study.py](../../src/fixed_nozzle_trade_study.py)

**Engineering purpose:** Present the corresponding specific-impulse comparison for the predefined fixed-geometry configurations.

**Analytical significance:** The visualization complements the thrust comparison and supports interpretation of multiple performance quantities within the same engineering trade study.

### Figure 16 — Fixed-Nozzle Mean Thrust Comparison

![Fixed-Nozzle Mean Thrust Comparison](Fixed-Nozzle%20Mean%20Thrust%20Comparison.png)

**Associated source code:** [fixed_nozzle_trade_study.py](../../src/fixed_nozzle_trade_study.py)

**Engineering purpose:** Consolidate the discrete configuration results into a comparative aggregate-performance visualization.

**Analytical significance:** The figure documents the use of a common quantitative comparison criterion within the original engineering trade study.

The aggregate values depend on the prescribed operating conditions and do not represent measured mission performance.

### Figure 17 — Continuous Fixed-Nozzle Optimization

![Continuous Fixed-Nozzle Optimization](Continuous%20Fixed-Nozzle%20Optimization.png)

**Associated source code:** [optimize_fixed_nozzle.py](../../src/optimize_fixed_nozzle.py)

**Engineering purpose:** Visualize the continuous mathematical objective evaluated during the fixed-geometry investigation.

**Analytical significance:** The figure documents the transition from comparison of discrete alternatives to continuous numerical analysis.

The visualization supports interpretation of objective-function behavior and the limitations of treating a mathematical result as a complete physical engineering design.

---

## 7. Sensitivity Analysis

The sensitivity figures document the dependence of computational results on selected model parameters and analytical assumptions.

### Figure 18 — Altitude-Weighting Sensitivity

![Altitude-Weighting Sensitivity](Altitude-Weighting%20Sensitivity.png)

**Associated source code:** [nozzle_sensitivity.py](../../src/nozzle_sensitivity.py)

**Engineering purpose:** Document the influence of alternative operating-condition weighting assumptions on the mathematical investigation.

**Analytical significance:** The visualization compares the illustrative weighting scenarios established in the original computational study.

The figure demonstrates that mathematical conclusions depend on the formulation of the selected objective function.

The weighting scenarios do not represent experimentally established mission requirements.

### Figure 19 — Chamber Pressure Sensitivity

![Chamber Pressure Sensitivity](Chamber%20Pressure%20Sensitivity.png)

**Associated source code:** [chamber_pressure_sensitivity.py](../../src/chamber_pressure_sensitivity.py)

**Engineering purpose:** Document the original computational sensitivity investigation associated with chamber pressure.

**Analytical significance:** The figure supports interpretation of model-parameter dependence within the prescribed thermodynamic assumptions.

The results represent controlled computational parameter variation rather than experimental engine testing.

### Figure 20 — Chamber Temperature Sensitivity

![Chamber Temperature Sensitivity](Chamber%20Temperature%20Sensitivity.png)

**Associated source code:** [chamber_temperature_sensitivity.py](../../src/chamber_temperature_sensitivity.py)

**Engineering purpose:** Document the original computational sensitivity investigation associated with chamber temperature.

**Analytical significance:** The figure supports interpretation of the dependence of calculated quantities on prescribed thermodynamic conditions.

Interpretation requires consideration of the applicable temperature ranges and limitations of the underlying thermodynamic property data.

---

## 8. Computational Verification

The verification figures provide graphical documentation of the physical-consistency assessments associated with the numerical investigation.

### Figure 21 — Verified Optimal Expansion Ratio vs. Altitude

![Verified Optimal Expansion Ratio vs. Altitude](Verified%20Optimal%20Expansion%20Ratio%20vs.%20Altitude.png)

**Associated source code:** [verify_nozzle_optimization.py](../../src/verify_nozzle_optimization.py)

**Engineering purpose:** Document the independent numerical consistency assessment associated with the altitude-dependent mathematical solutions.

**Analytical significance:** The figure distinguishes the mathematical solutions obtained within the permitted computational domain from the influence of imposed numerical boundaries.

The visualization supports the interpretation of constrained numerical results.

### Figure 22 — Nozzle Exit Pressure vs. Ambient Pressure

![Nozzle Exit Pressure vs. Ambient Pressure](Nozzle%20Exit%20Pressure%20vs.%20Ambient%20Pressure.png)

**Associated source code:** [verify_nozzle_optimization.py](../../src/verify_nozzle_optimization.py)

**Engineering purpose:** Present the pressure comparison used in the original computational verification investigation.

**Analytical significance:** The figure provides graphical evidence supporting the physical-consistency assessment of the numerical results.

The comparison addresses consistency with the implemented mathematical relationships rather than experimental validation.

Additional numerical verification records are available in the [verification directory](../verification/).

---

## 9. Scientific Visualization Methodology

The original engineering figures were generated using Python and Matplotlib.

The visualization methodology incorporates:

- Continuous numerical relationship plots.
- Comparative performance curves.
- Discrete configuration comparisons.
- Parametric sensitivity visualizations.
- Mathematical objective-function visualizations.
- Numerical verification plots.
- Engineering axis labels and physical units.
- Legends distinguishing computational formulations and analytical scenarios.
- Gridlines supporting quantitative interpretation.

The figures communicate both computational findings and the relationships between the underlying engineering quantities.

## 10. Engineering Interpretation and Limitations

The figures must be interpreted within the scope of the original academic investigation.

The computational visualizations do not independently establish experimental accuracy, hardware feasibility, or flight-qualified performance.

The underlying models incorporate steady-state, one-dimensional, adiabatic, and isentropic assumptions, together with prescribed thermodynamic conditions and simplified gas composition.

The investigation does not include multidimensional flow, detailed nozzle contour development, structural analysis, thermal management, experimental testing, or trajectory simulation.

The graphical results therefore document the behavior of the implemented mathematical formulations rather than the complete physical behavior of an actual propulsion system.

## 11. Figure Preservation and Traceability

All 22 original figures are preserved in their native PNG format.

The figure numbering used in this README provides a repository-specific organizational sequence and may differ from the numbering used in the original final technical report.

The associated source code references establish traceability between the computational implementation and the corresponding graphical results.

The original figures have not been retrospectively modified for repository presentation.

## 12. Demonstrated Engineering Competencies

| Competency | Application |
|---|---|
| Scientific Visualization | Development and organization of 22 original engineering figures |
| Computational Data Analysis | Interpretation of numerical relationships and comparative results |
| Applied Thermodynamics | Visualization of thermodynamic-model dependence |
| Fluid Mechanics | Interpretation of compressible-flow relationships |
| Engineering Trade Studies | Comparative visualization of theoretical configurations |
| Numerical Analysis | Visualization of mathematical objectives and constraints |
| Sensitivity Analysis | Assessment of computational dependence on prescribed assumptions |
| Computational Verification | Graphical documentation of numerical consistency |
| Technical Communication | Presentation of engineering results using labeled scientific figures |
| Engineering Judgment | Recognition of computational assumptions and physical limitations |

## 13. Related Repository Resources

- [Main Project Overview](../../README.md)
- [Engineering Documentation](../../documentation/)
- [Computational Source Code](../../src/)
- [Engineering Results Overview](../README.md)
- [Numerical Results](../tables/)
- [Computational Verification Records](../verification/)
- [Technical Presentation](../../presentation/)

## Authorship

All 22 original engineering figures were developed by Addisyn Carruthers as part of MAE 417 – Propulsion Systems at Old Dominion University.

The figures are preserved as graphical documentation of the original academic computational engineering investigation.
