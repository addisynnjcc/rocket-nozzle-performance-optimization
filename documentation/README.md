# Engineering Documentation

## Overview

This directory preserves the original engineering documentation developed throughout the MAE 417 Rocket Nozzle Optimization project at Old Dominion University.

The documentation establishes a traceable progression from initial problem formulation and theoretical research through analytical development, computational implementation, verification, and final technical reporting.

Collectively, these documents demonstrate the application of a structured engineering research methodology rather than an isolated computational exercise.

## Document Index

| Document | Engineering Purpose |
|---|---|
| [Project Definition](Project%20Definition.docx) | Research formulation, objectives, scope, assumptions, and preliminary computational methodology |
| [Preliminary Research and Calculations](Preliminary%20Research%20%26%20Calculations.docx) | Literature research, governing equations, analytical reference calculations, and verification planning |
| [Final Technical Report](Carruthers_MAE417_ComputerProject_FinalReport.docx) | Comprehensive documentation of the completed computational investigation, results, verification, and engineering conclusions |

## 1. Project Definition

**Original file:** `Project Definition.docx`

### Purpose

The project definition establishes the engineering research problem, technical objectives, modeling boundaries, preliminary assumptions, and proposed computational methodology.

The document provides the foundation against which subsequent engineering activities and computational results can be evaluated.

### Technical Content

- Research problem formulation and engineering hypothesis.
- Definition of the computational investigation and its intended outputs.
- Establishment of modeling assumptions and scope boundaries.
- Identification of preliminary operating parameters.
- Selection of governing thermodynamic and compressible-flow relationships.
- Definition of the preliminary computational methodology.
- Formulation of an optimization objective.
- Identification of anticipated engineering results.
- Recognition of limitations associated with idealized flow modeling.

### Engineering Significance

The project definition demonstrates the importance of establishing a clearly bounded engineering problem before computational implementation.

Particular emphasis is placed on distinguishing theoretical performance predictions from physically realizable nozzle behavior. The document explicitly recognizes that a one-dimensional isentropic formulation cannot independently predict shock-induced flow separation.

The preliminary optimization objective is formulated using altitude-averaged specific impulse. The completed investigation subsequently emphasizes thrust-based objectives, reflecting the development of the analytical methodology throughout the project.

This distinction preserves the historical progression of the research rather than retrospectively presenting the preliminary methodology as identical to the final implementation.

## 2. Preliminary Research and Calculations

**Original file:** `Preliminary Research & Calculations.docx`

### Purpose

This document establishes the theoretical and analytical foundation required for computational model development.

Published engineering relationships and reference atmospheric data are investigated before implementation in Python. Preliminary analytical calculations provide independent reference quantities against which computational predictions can be assessed.

### Theoretical Research

The background research examines:

- Converging-diverging nozzle operation.
- Subsonic, sonic, and supersonic compressible-flow behavior.
- Choked-flow conditions.
- Isentropic thermodynamic relationships.
- Nozzle exit-state calculations.
- Momentum and pressure contributions to thrust.
- Specific impulse as a propulsion performance metric.
- Atmospheric pressure and temperature variation.
- Physical limitations associated with overexpanded nozzle flow.

### Analytical Development

The document develops the mathematical relationships required to characterize the theoretical behavior of the nozzle and its surrounding atmospheric environment.

The analytical work connects conservation principles, thermodynamic relationships, geometric parameters, and propulsion performance quantities.

Preliminary reference calculations establish a basis for evaluating the numerical implementation and interpreting the physical behavior represented by the computational models.

### Verification Planning

The preliminary documentation establishes verification procedures and numerical acceptance criteria before completion of the computational investigation.

The verification approach emphasizes:

- Consistency with governing analytical relationships.
- Evaluation of reference conditions.
- Numerical accuracy and residual assessment.
- Conservation-based consistency.
- Interpretation of results within the assumptions of the mathematical model.

### Engineering Significance

This document demonstrates the integration of literature research, analytical reasoning, mathematical formulation, and computational verification planning.

The preliminary calculations provide an independent analytical foundation for assessing the subsequent Python implementation.

The document also recognizes that mathematical consistency does not eliminate uncertainty associated with simplified physical assumptions.

## 3. Final Technical Report

**Original file:** `Carruthers_MAE417_ComputerProject_FinalReport.docx`

**Report title:** Rocket Nozzle Performance and Expansion-Ratio Optimization

**Author:** Addisyn Carruthers

**Institution:** Old Dominion University

**Course:** MAE 417 – Propulsion Systems

**Date:** November 19, 2026

### Purpose

The final technical report constitutes the primary scholarly deliverable of the completed engineering investigation.

It consolidates the theoretical foundation, computational methodology, comparative thermodynamic assessment, engineering results, verification activities, sensitivity investigations, and conclusions into a formal technical document.

### Research Methodology

The completed investigation incorporates:

- Standard-atmosphere boundary-condition modeling.
- Calorically perfect ideal-gas thermodynamic modeling.
- Cantera-based temperature-dependent thermodynamic modeling.
- Comparative computational analysis.
- Numerical root-finding methods.
- Parametric performance assessment.
- Numerical optimization.
- Fixed-geometry engineering trade studies.
- Sensitivity analysis.
- Conservation-based and numerical verification.

### Engineering Discussion

The report examines the relationship between mathematical performance objectives, atmospheric conditions, thermodynamic assumptions, and nozzle geometry.

The investigation distinguishes between optimization at an individual operating condition and the evaluation of a fixed geometry across multiple operating conditions.

The report further recognizes that numerical optima are conditional on the selected objective function, imposed constraints, and assumptions governing the computational model.

### Verification and Limitations

The final report documents the assessment of numerical consistency and conservation relationships within the implemented computational formulations.

The investigation distinguishes computational verification from experimental validation and explicitly acknowledges the limitations of steady, one-dimensional, adiabatic, and isentropic modeling.

The computational predictions are not presented as experimentally validated or flight-qualified propulsion performance.

### Scholarly References

The report includes references supporting the theoretical development and interpretation of the investigation, including:

- NASA Glenn Research Center technical resources.
- U.S. Standard Atmosphere, 1976.
- Cantera thermodynamic documentation.
- GRI-Mech thermodynamic data.
- NASA Chemical Equilibrium with Applications literature.
- Published research concerning overexpanded nozzle flow, flow separation, and associated physical limitations.

The original report should be consulted for the complete bibliography and detailed technical discussion.

## Engineering Development Process

The three documents establish the following progression:

| Development Stage | Supporting Documentation |
|---|---|
| Problem formulation | Project Definition |
| Requirements and scope establishment | Project Definition |
| Literature research | Preliminary Research and Calculations |
| Mathematical formulation | Preliminary Research and Calculations |
| Analytical reference calculations | Preliminary Research and Calculations |
| Verification planning | Preliminary Research and Calculations |
| Computational implementation | Final Technical Report |
| Comparative engineering analysis | Final Technical Report |
| Results interpretation | Final Technical Report |
| Verification and limitations | Final Technical Report |
| Technical conclusions | Final Technical Report |

## Demonstrated Engineering Competencies

- Engineering problem formulation.
- Technical scope and requirements definition.
- Scholarly literature research.
- Applied thermodynamics.
- Compressible-flow theory.
- Analytical calculation development.
- Computational methodology development.
- Numerical verification planning.
- Critical interpretation of engineering results.
- Identification of modeling limitations.
- Formal technical writing.
- Engineering documentation and traceability.

## Related Repository Resources

- [Computational Source Code](../src/)
- [Engineering Results](../results/)
- [Engineering Figures](../results/figures/)
- [Numerical Results](../results/tables/)
- [Computational Verification](../results/verification/)
- [Technical Presentation](../presentation/)

## Document Preservation

All three documents are preserved in their original Microsoft Word format to retain their original content, equations, tables, figures, references, and formatting.

The final technical report represents the completed investigation, while the project definition and preliminary research documents preserve the historical development of the engineering methodology.

## Authorship

All original engineering documentation was developed by Addisyn Carruthers as part of MAE 417 – Propulsion Systems at Old Dominion University.
