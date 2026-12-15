import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar

from atmosphere import atmospheric_conditions
from nozzle_cantera_sweep import solve_cantera_nozzle


# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

G0 = 9.80665
THROAT_AREA = 0.001

LOWER_BOUND = 5.0
UPPER_BOUND = 40.0

altitudes_km = np.arange(0, 31, 5)

ambient_pressures = np.array([
    atmospheric_conditions(h * 1000)[1]
    for h in altitudes_km
])

sea_level_pressure = ambient_pressures[0]


# --------------------------------------------------
# PERFORMANCE MODEL
# --------------------------------------------------

def thrust_at_altitude(ratio, ambient_pressure):

    state = solve_cantera_nozzle(ratio)

    exit_area = ratio * THROAT_AREA

    # Adjust the sea-level thrust to the
    # requested ambient pressure.
    thrust = (
        state["thrust"]
        + (sea_level_pressure - ambient_pressure)
        * exit_area
    )

    return thrust


def mean_thrust(ratio):

    thrust_values = [
        thrust_at_altitude(ratio, pressure)
        for pressure in ambient_pressures
    ]

    return np.mean(thrust_values)


# --------------------------------------------------
# CONTINUOUS OPTIMIZATION
# --------------------------------------------------

result = minimize_scalar(
    lambda ratio: -mean_thrust(ratio),
    bounds=(LOWER_BOUND, UPPER_BOUND),
    method="bounded",
    options={"xatol": 1e-8}
)

if not result.success:
    raise RuntimeError("Fixed-nozzle optimization failed.")

optimal_ratio = result.x
optimal_mean_thrust = mean_thrust(optimal_ratio)


# --------------------------------------------------
# BASELINE COMPARISON
# --------------------------------------------------

baseline_ratio = 10.0
candidate_ratio = 15.0

baseline_thrust = mean_thrust(baseline_ratio)
candidate_thrust = mean_thrust(candidate_ratio)

improvement = (
    (optimal_mean_thrust - baseline_thrust)
    / baseline_thrust * 100
)


# --------------------------------------------------
# PRINT RESULTS
# --------------------------------------------------

print("\nContinuous Fixed-Nozzle Optimization")
print("-" * 55)

print(f"Optimization successful: {result.success}")
print(f"Function evaluations: {result.nfev}")

print("\nOPTIMAL FIXED NOZZLE")
print(f"Expansion ratio: {optimal_ratio:.6f}")
print(f"Mean thrust: {optimal_mean_thrust:.2f} N")

print("\nBASELINE COMPARISON")
print(f"Baseline ratio: {baseline_ratio:.2f}")
print(f"Baseline mean thrust: {baseline_thrust:.2f} N")
print(f"Ratio 15 mean thrust: {candidate_thrust:.2f} N")
print(f"Optimized mean thrust: {optimal_mean_thrust:.2f} N")
print(f"Improvement over baseline: {improvement:.4f}%")


# --------------------------------------------------
# PERFORMANCE CURVE
# --------------------------------------------------

ratios = np.linspace(
    LOWER_BOUND, UPPER_BOUND, 141
)

mean_thrust_values = np.array([
    mean_thrust(ratio)
    for ratio in ratios
])

plt.figure(figsize=(10, 6))

plt.plot(
    ratios,
    mean_thrust_values,
    linewidth=2,
    label="Mean Thrust"
)

plt.scatter(
    optimal_ratio,
    optimal_mean_thrust,
    color="red",
    s=80,
    zorder=5,
    label="Continuous Optimum"
)

plt.axvline(
    baseline_ratio,
    linestyle="--",
    color="gray",
    label="Baseline Ratio = 10"
)

plt.axvline(
    candidate_ratio,
    linestyle=":",
    color="green",
    label="Previous Best Candidate = 15"
)

plt.xlabel("Expansion Ratio (Ae/At)")
plt.ylabel("Mean Thrust (N)")
plt.title(
    "Continuous Fixed-Nozzle Optimization"
)

plt.legend()
plt.grid(True)
plt.tight_layout()


# --------------------------------------------------
# VERIFICATION
# --------------------------------------------------

assert LOWER_BOUND <= optimal_ratio <= UPPER_BOUND

assert optimal_mean_thrust >= candidate_thrust - 0.01

assert optimal_mean_thrust >= baseline_thrust - 0.01

print("\nContinuous optimization verification: PASS")

plt.show()
