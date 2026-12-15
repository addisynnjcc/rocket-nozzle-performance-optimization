# Technical Presentation

## Overview

This directory contains the original technical presentation developed for the MAE 417 Rocket Nozzle Optimization project at Old Dominion University.

The presentation synthesizes the theoretical foundations, computational methodology, comparative thermodynamic analysis, engineering findings, numerical verification, and physical limitations of the completed investigation.

The presentation complements the formal technical report by communicating the engineering significance of the research through structured visual technical communication.

## Presentation Materials

| File | Description |
|---|---|
| [Technical Presentation Slides](Carruthers_RocketNozzleOptimization.pptx) | Original ten-slide PowerPoint presentation documenting the computational investigation and principal engineering findings |

## Presentation Information

**Title:** Rocket Nozzle Performance and Expansion-Ratio Optimization

**Presenter:** Addisyn Carruthers

**Institution:** Old Dominion University

**Course:** MAE 417 – Propulsion Systems

**Presentation Type:** Academic Engineering Research Presentation

## Presentation Structure

### Slide 1 — Title and Research Identification

Introduces the computational engineering investigation, identifies the author, and establishes the academic context of the research.

### Slide 2 — Project Introduction and Scope

Establishes the engineering motivation, problem statement, and research objectives.

The presentation introduces the relationship between nozzle geometry, atmospheric pressure, and theoretical propulsion performance, establishing the physical motivation for the computational investigation.

### Slide 3 — Governing Theory

Introduces the fundamental propulsion relationships underlying the computational models.

The theoretical discussion encompasses rocket thrust, nozzle expansion ratio, specific impulse, and the physical interpretation of optimal expansion.

These relationships establish the analytical foundation required to interpret the subsequent computational results.

### Slide 4 — Computational Methodology

Summarizes the two computational thermodynamic formulations and the scientific computing framework.

The presentation distinguishes the calorically perfect ideal-gas formulation from the Cantera-based formulation incorporating temperature-dependent thermodynamic properties and prescribed frozen gas composition.

The methodology identifies the governing assumptions, numerical methods, computational tools, and operating conditions associated with the investigation.

### Slide 5 — Sea-Level Nozzle Performance

Presents a comparative assessment of the ideal-gas and Cantera-based computational formulations.

The discussion distinguishes thrust from specific impulse and examines the influence of thermodynamic property assumptions on predicted performance.

The results illustrate why differences between computational formulations must be interpreted within the context of their underlying physical assumptions.

### Slide 6 — Altitude-Dependent Optimization

Examines the relationship between atmospheric conditions and theoretical nozzle performance.

The presentation distinguishes pressure-matched solutions from solutions governed by an imposed numerical constraint.

This distinction demonstrates the importance of recognizing whether a computational optimum represents an interior mathematical solution or an active constraint.

### Slide 7 — Fixed-Geometry Nozzle Optimization

Introduces the distinction between operating-point optimization and fixed-geometry engineering design.

The presentation evaluates the significance of the selected objective function and illustrates how the preferred mathematical solution depends on the prescribed operating conditions.

The discussion also recognizes that a broad objective-function maximum may indicate limited performance sensitivity to nearby design alternatives.

### Slide 8 — Sensitivity Analysis

Summarizes the sensitivity investigations associated with altitude weighting, chamber pressure, and chamber temperature.

The presentation emphasizes the importance of interpreting computational results through the governing physical relationships rather than relying exclusively on numerical trends.

The discussion also acknowledges uncertainty associated with high-temperature thermodynamic property extrapolation.

### Slide 9 — Conclusions

Consolidates the principal engineering findings, numerical verification results, modeling limitations, and recommendations for future investigation.

The presentation explicitly distinguishes internal computational consistency from experimental validation.

Potential future research includes higher-fidelity computational fluid dynamics, more representative thermodynamic modeling, experimental validation, and trajectory-based analysis.

### Slide 10 — References

Identifies the scholarly and technical resources supporting the theoretical development, computational methodology, and interpretation of results.

Referenced resources include:

- NASA Glenn Research Center propulsion theory.
- U.S. Standard Atmosphere, 1976.
- Cantera thermodynamic documentation.
- GRI-Mech thermodynamic data.
- SciPy numerical methods documentation.
- NASA literature concerning chemical equilibrium.
- Published technical research concerning nozzle flow separation.

The original final technical report contains the complete scholarly citations.

## Technical Communication Approach

The presentation follows a structured engineering narrative:

1. Establish the engineering problem and research motivation.
2. Introduce the governing physical relationships.
3. Explain the computational methodology and assumptions.
4. Present comparative engineering results.
5. Interpret numerical optimization and sensitivity findings.
6. Discuss verification and physical limitations.
7. Communicate conclusions and opportunities for future research.

This organization establishes a logical progression from engineering theory to computational implementation and critical interpretation.

The presentation uses engineering figures, comparative numerical tables, theoretical relationships, and concise technical explanations to communicate the investigation.

## Demonstrated Engineering Competencies

| Competency | Application |
|---|---|
| Technical Communication | Presentation of complex engineering concepts through structured visual communication |
| Engineering Reasoning | Interpretation of computational findings using governing physical principles |
| Data Visualization | Communication of numerical relationships through engineering figures |
| Thermodynamic Analysis | Comparison of differing computational thermodynamic formulations |
| Numerical Methods | Explanation of computational solution methods and mathematical constraints |
| Engineering Judgment | Recognition of objective-function dependence and modeling limitations |
| Verification | Distinction between numerical consistency and experimental validation |
| Scholarly Research | Integration and attribution of technical literature |

## Relationship to the Engineering Documentation

The presentation provides a condensed technical overview of the completed investigation.

For comprehensive mathematical development, detailed computational methodology, quantitative results, verification procedures, and scholarly references, consult the original final technical report.

Additional supporting materials are available throughout the repository:

- [Engineering Documentation](../documentation/)
- [Final Technical Report](../documentation/Carruthers_MAE417_ComputerProject_FinalReport.docx)
- [Computational Source Code](../src/)
- [Engineering Figures](../results/figures/)
- [Numerical Results](../results/tables/)
- [Computational Verification](../results/verification/)

## Material Preservation and Availability

The original PowerPoint presentation is preserved in its native file format to maintain its original content, graphical elements, equations, tables, and formatting.

A recorded oral presentation was also completed as part of the original academic project but has been intentionally excluded from this public repository at the author's discretion.

## Authorship

All original presentation materials were developed by Addisyn Carruthers as part of MAE 417 – Propulsion Systems at Old Dominion University.
