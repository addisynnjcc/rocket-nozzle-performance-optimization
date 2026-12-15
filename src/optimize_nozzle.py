import numpy as np
from scipy.optimize import minimize_scalar, brentq

from nozzle_cantera_sweep import solve_cantera_nozzle
from atmosphere import atmospheric_conditions


# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

G0 = 9.80665
LOWER_BOUND = 5.0
UPPER_BOUND = 40.0

_, ambient_pressure = atmospheric_conditions(0.0)


# --------------------------------------------------
# OBJECTIVE FUNCTION
# --------------------------------------------------

def negative_thrust(expansion_ratio):
    result = solve_cantera_nozzle(expansion_ratio)
    return -result["thrust"]


# --------------------------------------------------
# NUMERICAL OPTIMIZATION
# --------------------------------------------------

optimization = minimize_scalar(
    negative_thrust,
    bounds=(LOWER_BOUND, UPPER_BOUND),
    method="bounded",
    options={"xatol": 1e-8}
)

if not optimization.success:
    raise RuntimeError(
        f"Optimization failed: {optimization.message}"
    )

optimal_ratio = optimization.x
optimal_result = solve_cantera_nozzle(optimal_ratio)


# --------------------------------------------------
# INDEPENDENT PRESSURE-MATCHING CHECK
# --------------------------------------------------

def pressure_residual(expansion_ratio):
    result = solve_cantera_nozzle(expansion_ratio)
    return result["exit_pressure"] - ambient_pressure


pressure_matched_ratio = brentq(
    pressure_residual,
    LOWER_BOUND,
    UPPER_BOUND
)

pressure_match_error = abs(
    optimal_result["exit_pressure"] - ambient_pressure
)


# --------------------------------------------------
# BASELINE COMPARISON
# --------------------------------------------------

baseline_result = solve_cantera_nozzle(10.0)

thrust_improvement = (
    (optimal_result["thrust"] - baseline_result["thrust"])
    / baseline_result["thrust"]
) * 100

isp_improvement = (
    (optimal_result["isp"] - baseline_result["isp"])
    / baseline_result["isp"]
) * 100


# --------------------------------------------------
# RESULTS
# --------------------------------------------------

print("\nSea-Level Nozzle Optimization")
print("-" * 55)

print(f"Optimization successful: {optimization.success}")
print(f"Function evaluations: {optimization.nfev}")

print("\nOPTIMAL NOZZLE")
print(f"Expansion ratio: {optimal_ratio:.6f}")
print(f"Thrust: {optimal_result['thrust']:.2f} N")
print(f"Specific impulse: {optimal_result['isp']:.2f} s")
print(f"Exit Mach number: {optimal_result['exit_mach']:.4f}")
print(
    f"Exit pressure: "
    f"{optimal_result['exit_pressure']/1000:.4f} kPa"
)

print("\nPRESSURE-MATCHING VERIFICATION")
print(
    f"Ambient pressure: {ambient_pressure/1000:.4f} kPa"
)
print(
    f"Pressure-matched ratio: {pressure_matched_ratio:.6f}"
)
print(
    f"Exit pressure error: {pressure_match_error:.6f} Pa"
)
print(
    f"Expansion-ratio difference: "
    f"{abs(optimal_ratio - pressure_matched_ratio):.8f}"
)

print("\nBASELINE COMPARISON")
print(f"Baseline expansion ratio: 10.0")
print(f"Baseline thrust: {baseline_result['thrust']:.2f} N")
print(f"Optimal thrust: {optimal_result['thrust']:.2f} N")
print(f"Thrust improvement: {thrust_improvement:.4f}%")

print(f"\nBaseline Isp: {baseline_result['isp']:.2f} s")
print(f"Optimal Isp: {optimal_result['isp']:.2f} s")
print(f"Isp improvement: {isp_improvement:.4f}%")

# Numerical acceptance checks
assert LOWER_BOUND <= optimal_ratio <= UPPER_BOUND
assert optimal_result["thrust"] >= baseline_result["thrust"]
assert abs(optimal_ratio - pressure_matched_ratio) < 0.01

print("\nOptimization verification: PASS")
