import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

from nozzle_cantera import (
    isentropic_state,
    throat,
    throat_pressure,
    mass_flow,
    THROAT_AREA
)

from atmosphere import atmospheric_conditions

# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

G0 = 9.80665

EXPANSION_RATIOS = np.linspace(5.0, 40.0, 71)

_, AMBIENT_PRESSURE = atmospheric_conditions(0.0)

# --------------------------------------------------
# REUSABLE CANTERA NOZZLE SOLVER
# --------------------------------------------------

def solve_cantera_nozzle(expansion_ratio):
    """
    Calculate supersonic nozzle exit conditions
    for a specified expansion ratio.
    """

    if expansion_ratio <= 1.0:
        raise ValueError("Expansion ratio must exceed 1.")

    exit_area = expansion_ratio * THROAT_AREA

    target_mass_flux = mass_flow / exit_area

    def exit_residual(pressure):
        state = isentropic_state(pressure)
        return state["mass_flux"] - target_mass_flux

    # Supersonic branch: pressure below throat pressure
    exit_pressure = brentq(
        exit_residual,
        1.0,
        0.999 * throat_pressure
    )

    exit_state = isentropic_state(exit_pressure)

    thrust = (
        mass_flow * exit_state["velocity"]
        + (exit_state["pressure"] - AMBIENT_PRESSURE)
        * exit_area
    )

    isp = thrust / (mass_flow * G0)

    return {
        "expansion_ratio": expansion_ratio,
        "exit_mach": exit_state["mach"],
        "exit_temperature": exit_state["temperature"],
        "exit_pressure": exit_state["pressure"],
        "exit_velocity": exit_state["velocity"],
        "mass_flow": mass_flow,
        "exit_area": exit_area,
        "thrust": thrust,
        "isp": isp
    }

# --------------------------------------------------
# PARAMETRIC SWEEP
# --------------------------------------------------

results = []

for expansion_ratio in EXPANSION_RATIOS:
    result = solve_cantera_nozzle(expansion_ratio)
    results.append(result)

# --------------------------------------------------
# RESULTS
# --------------------------------------------------

print("\nCantera Expansion-Ratio Sweep")
print("-" * 70)

print(
    f"{'Expansion':>12} "
    f"{'Exit Mach':>12} "
    f"{'Exit P (kPa)':>15} "
    f"{'Thrust (N)':>15} "
    f"{'Isp (s)':>12}"
)

print("-" * 70)

for result in results:
    if result["expansion_ratio"] in [5, 10, 15, 20, 25, 30, 35, 40]:
        print(
            f"{result['expansion_ratio']:12.1f} "
            f"{result['exit_mach']:12.4f} "
            f"{result['exit_pressure']/1000:15.2f} "
            f"{result['thrust']:15.2f} "
            f"{result['isp']:12.2f}"
        )


print("\nParametric sweep completed successfully!")
print(f"Total nozzle configurations: {len(results)}")

# --------------------------------------------------
# PERFORMANCE PLOTS
# --------------------------------------------------

# Extract results from the parametric sweep
expansion_ratios = np.array([
    r["expansion_ratio"] for r in results
])

exit_mach = np.array([
    r["exit_mach"] for r in results
])

exit_pressure = np.array([
    r["exit_pressure"] / 1000 for r in results
])

thrust = np.array([
    r["thrust"] for r in results
])

isp = np.array([
    r["isp"] for r in results
])

# Figure 1 - Exit Mach Number
plt.figure(figsize=(9, 5))
plt.plot(expansion_ratios, exit_mach, linewidth=2)
plt.xlabel("Expansion Ratio (Ae/At)")
plt.ylabel("Exit Mach Number")
plt.title("Exit Mach Number vs. Expansion Ratio")
plt.grid(True)
plt.tight_layout()

# Figure 2 - Exit Pressure
plt.figure(figsize=(9, 5))
plt.plot(expansion_ratios, exit_pressure, linewidth=2)
plt.axhline(
    AMBIENT_PRESSURE / 1000,
    color="red",
    linestyle="--",
    label="Sea-Level Ambient Pressure"
)
plt.xlabel("Expansion Ratio (Ae/At)")
plt.ylabel("Exit Pressure (kPa)")
plt.title("Exit Pressure vs. Expansion Ratio")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Figure 3 - Thrust
plt.figure(figsize=(9, 5))
plt.plot(expansion_ratios, thrust, linewidth=2)
plt.xlabel("Expansion Ratio (Ae/At)")
plt.ylabel("Thrust (N)")
plt.title("Sea-Level Thrust vs. Expansion Ratio")
plt.grid(True)
plt.tight_layout()

# Figure 4 - Specific Impulse
plt.figure(figsize=(9, 5))
plt.plot(expansion_ratios, isp, linewidth=2)
plt.xlabel("Expansion Ratio (Ae/At)")
plt.ylabel("Specific Impulse (s)")
plt.title("Sea-Level Specific Impulse vs. Expansion Ratio")
plt.grid(True)
plt.tight_layout()

# Display all four figures
plt.show()
