import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

from atmosphere import atmospheric_conditions
from nozzle_cantera_sweep import solve_cantera_nozzle

# --------------------------------------------------
# FINAL NOZZLE OPTIMIZATION VERIFICATION
# --------------------------------------------------

ALTITUDES_KM = np.array([0, 5, 10, 15, 20, 25, 30])

MIN_RATIO = 5.0
MAX_RATIO = 40.0

PRESSURE_TOLERANCE = 1.0  # Pa

# --------------------------------------------------
# PRESSURE-MATCHING VERIFICATION
# --------------------------------------------------

print("\nFinal Nozzle Optimization Verification")
print("-" * 85)

print(
    f"{'Altitude':>10}"
    f"{'Optimal Ratio':>17}"
    f"{'Exit P (kPa)':>17}"
    f"{'Ambient P (kPa)':>19}"
    f"{'Status':>15}"
)

print("-" * 85)

ratios = []
pressure_errors = []

for altitude in ALTITUDES_KM:

    _, ambient_pressure = atmospheric_conditions(
        altitude * 1000
    )

    def pressure_residual(ratio):
        result = solve_cantera_nozzle(ratio)
        return result["exit_pressure"] - ambient_pressure

    residual_min = pressure_residual(MIN_RATIO)
    residual_max = pressure_residual(MAX_RATIO)

    # Check whether pressure matching is possible
    # within the permitted expansion-ratio interval.

    if residual_min * residual_max <= 0:

        optimal_ratio = brentq(
            pressure_residual,
            MIN_RATIO,
            MAX_RATIO,
            xtol=1e-10
        )

        status = "MATCHED"

    elif residual_min < 0:

        optimal_ratio = MIN_RATIO
        status = "LOWER LIMIT"

    else:

        optimal_ratio = MAX_RATIO
        status = "UPPER LIMIT"

    result = solve_cantera_nozzle(optimal_ratio)

    exit_pressure = result["exit_pressure"]

    pressure_error = abs(
        exit_pressure - ambient_pressure
    )

    ratios.append(optimal_ratio)
    pressure_errors.append(pressure_error)

    print(
        f"{altitude:10.0f}"
        f"{optimal_ratio:17.4f}"
        f"{exit_pressure/1000:17.4f}"
        f"{ambient_pressure/1000:19.4f}"
        f"{status:>15}"
    )

    if status == "MATCHED":
        assert pressure_error < PRESSURE_TOLERANCE

print("\nPressure-matching verification: PASS")

# --------------------------------------------------
# PLOT 1: OPTIMAL EXPANSION RATIO
# --------------------------------------------------

plt.figure(figsize=(9, 5))

plt.plot(
    ALTITUDES_KM,
    ratios,
    marker="o",
    linewidth=2
)

plt.axhline(
    MAX_RATIO,
    color="red",
    linestyle="--",
    label="Maximum Permitted Ratio"
)

plt.xlabel("Altitude (km)")
plt.ylabel("Expansion Ratio (Ae/At)")
plt.title("Verified Optimal Expansion Ratio vs. Altitude")
plt.legend()
plt.grid(True)
plt.tight_layout()

# --------------------------------------------------
# PLOT 2: PRESSURE MATCHING
# --------------------------------------------------

exit_pressures = []
ambient_pressures = []

for altitude, ratio in zip(ALTITUDES_KM, ratios):

    _, ambient_pressure = atmospheric_conditions(
        altitude * 1000
    )

    result = solve_cantera_nozzle(ratio)

    exit_pressures.append(
        result["exit_pressure"] / 1000
    )

    ambient_pressures.append(
        ambient_pressure / 1000
    )

plt.figure(figsize=(9, 5))

plt.plot(
    ALTITUDES_KM,
    exit_pressures,
    marker="o",
    label="Nozzle Exit Pressure"
)

plt.plot(
    ALTITUDES_KM,
    ambient_pressures,
    marker="s",
    linestyle="--",
    label="Ambient Pressure"
)

plt.xlabel("Altitude (km)")
plt.ylabel("Pressure (kPa)")
plt.title("Nozzle Exit Pressure vs. Ambient Pressure")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.show()
