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


# --------------------------------------------------
# ALTITUDE-DEPENDENT PERFORMANCE
# --------------------------------------------------

def nozzle_performance(expansion_ratio, altitude_m):

    # Existing Cantera solution at sea level
    state = solve_cantera_nozzle(expansion_ratio)

    # Atmospheric pressure at specified altitude
    _, ambient_pressure = atmospheric_conditions(
        altitude_m
    )

    # Existing thrust is evaluated at sea level.
    # Recover momentum thrust by removing the
    # sea-level pressure contribution.
    _, sea_level_pressure = atmospheric_conditions(0.0)

    exit_area = expansion_ratio * THROAT_AREA

    momentum_thrust = (
        state["thrust"]
        - (state["exit_pressure"] - sea_level_pressure)
        * exit_area
    )

    # Recalculate thrust at requested altitude
    thrust = (
        momentum_thrust
        + (state["exit_pressure"] - ambient_pressure)
        * exit_area
    )

    # Recover mass flow rate from the original
    # sea-level thrust and specific impulse
    mass_flow = state["thrust"] / (state["isp"] * G0)

    isp = thrust / (mass_flow * G0)

    return {
        "thrust": thrust,
        "isp": isp,
        "exit_pressure": state["exit_pressure"],
        "ambient_pressure": ambient_pressure
    }


# --------------------------------------------------
# OPTIMIZE AT EACH ALTITUDE
# --------------------------------------------------

optimal_ratios = []
optimal_thrusts = []
optimal_isp = []
ambient_pressures = []

print("\nAltitude-Dependent Nozzle Optimization")
print("-" * 80)

print(
    f"{'Altitude':>10}"
    f"{'Optimal Ratio':>17}"
    f"{'Thrust (N)':>15}"
    f"{'Isp (s)':>12}"
    f"{'Ambient P (kPa)':>18}"
)

print("-" * 80)

for altitude_km in altitudes_km:

    altitude_m = altitude_km * 1000

    result = minimize_scalar(
        lambda e: -nozzle_performance(
            e, altitude_m
        )["thrust"],
        bounds=(LOWER_BOUND, UPPER_BOUND),
        method="bounded",
        options={"xatol": 1e-7}
    )

    if not result.success:
        raise RuntimeError(
            f"Optimization failed at {altitude_km} km."
        )

    best_ratio = result.x

    best = nozzle_performance(
        best_ratio, altitude_m
    )

    optimal_ratios.append(best_ratio)
    optimal_thrusts.append(best["thrust"])
    optimal_isp.append(best["isp"])
    ambient_pressures.append(
        best["ambient_pressure"] / 1000
    )

    print(
        f"{altitude_km:>10.0f}"
        f"{best_ratio:>17.4f}"
        f"{best['thrust']:>15.2f}"
        f"{best['isp']:>12.2f}"
        f"{best['ambient_pressure']/1000:>18.3f}"
    )


# --------------------------------------------------
# FIGURE 1: OPTIMAL EXPANSION RATIO
# --------------------------------------------------

plt.figure(figsize=(9, 5))

plt.plot(
    altitudes_km,
    optimal_ratios,
    marker="o",
    linewidth=2
)

plt.xlabel("Altitude (km)")
plt.ylabel("Optimal Expansion Ratio (Ae/At)")
plt.title(
    "Optimal Nozzle Expansion Ratio vs. Altitude"
)
plt.grid(True)
plt.tight_layout()


# --------------------------------------------------
# FIGURE 2: MAXIMUM THRUST
# --------------------------------------------------

plt.figure(figsize=(9, 5))

plt.plot(
    altitudes_km,
    optimal_thrusts,
    marker="o",
    linewidth=2
)

plt.xlabel("Altitude (km)")
plt.ylabel("Maximum Thrust (N)")
plt.title(
    "Maximum Nozzle Thrust vs. Altitude"
)
plt.grid(True)
plt.tight_layout()


# --------------------------------------------------
# FIGURE 3: MAXIMUM SPECIFIC IMPULSE
# --------------------------------------------------

plt.figure(figsize=(9, 5))

plt.plot(
    altitudes_km,
    optimal_isp,
    marker="o",
    linewidth=2
)

plt.xlabel("Altitude (km)")
plt.ylabel("Specific Impulse (s)")
plt.title(
    "Optimized Specific Impulse vs. Altitude"
)
plt.grid(True)
plt.tight_layout()


# --------------------------------------------------
# FINAL CHECKS
# --------------------------------------------------

assert all(
    LOWER_BOUND <= e <= UPPER_BOUND
    for e in optimal_ratios
)

assert np.isclose(
    optimal_ratios[0],
    7.325336,
    atol=0.01
)

print("\nAltitude optimization verification: PASS")

plt.show()
