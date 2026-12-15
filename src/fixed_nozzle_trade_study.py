import numpy as np
import matplotlib.pyplot as plt

from atmosphere import atmospheric_conditions
from nozzle_cantera_sweep import solve_cantera_nozzle

# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

G0 = 9.80665
THROAT_AREA = 0.001

altitudes_km = np.arange(0, 31, 5)

expansion_ratios = {
    "Sea-Level Optimized": 7.325336,
    "Baseline": 10.0,
    "Intermediate": 15.0,
    "High Expansion": 25.0,
    "Maximum Expansion": 40.0
}

_, sea_level_pressure = atmospheric_conditions(0.0)

# --------------------------------------------------
# PERFORMANCE FUNCTION
# --------------------------------------------------

def performance_at_altitude(ratio, altitude_m):

    state = solve_cantera_nozzle(ratio)

    _, ambient_pressure = atmospheric_conditions(
        altitude_m
    )

    exit_area = ratio * THROAT_AREA

    # Remove original sea-level pressure contribution
    momentum_thrust = (
        state["thrust"]
        - (state["exit_pressure"] - sea_level_pressure)
        * exit_area
    )

    # Recalculate thrust at altitude
    thrust = (
        momentum_thrust
        + (state["exit_pressure"] - ambient_pressure)
        * exit_area
    )

    mass_flow = (
        state["thrust"] / (state["isp"] * G0)
    )

    isp = thrust / (mass_flow * G0)

    return thrust, isp

# --------------------------------------------------
# EVALUATE FIXED NOZZLES
# --------------------------------------------------

results = {}

print("\nFixed-Geometry Nozzle Trade Study")
print("-" * 72)

for name, ratio in expansion_ratios.items():

    thrust_values = []
    isp_values = []

    for altitude_km in altitudes_km:

        thrust, isp = performance_at_altitude(
            ratio, altitude_km * 1000
        )

        thrust_values.append(thrust)
        isp_values.append(isp)

    results[name] = {
        "ratio": ratio,
        "thrust": np.array(thrust_values),
        "isp": np.array(isp_values),
        "mean_thrust": np.mean(thrust_values),
        "mean_isp": np.mean(isp_values)
    }


# --------------------------------------------------
# PRINT SUMMARY TABLE
# --------------------------------------------------

print(
    f"{'Configuration':<24}"
    f"{'Ratio':>10}"
    f"{'Mean Thrust (N)':>19}"
    f"{'Mean Isp (s)':>17}"
)

print("-" * 72)

for name, data in results.items():

    print(
        f"{name:<24}"
        f"{data['ratio']:>10.4f}"
        f"{data['mean_thrust']:>19.2f}"
        f"{data['mean_isp']:>17.2f}"
    )


# --------------------------------------------------
# IDENTIFY BEST CONFIGURATION
# --------------------------------------------------

best_name = max(
    results,
    key=lambda name: results[name]["mean_thrust"]
)

best = results[best_name]

print("\nBEST FIXED-GEOMETRY CONFIGURATION")
print("-" * 45)

print(f"Configuration: {best_name}")
print(f"Expansion ratio: {best['ratio']:.4f}")
print(f"Mean thrust: {best['mean_thrust']:.2f} N")
print(f"Mean Isp: {best['mean_isp']:.2f} s")


# --------------------------------------------------
# FIGURE 1: THRUST COMPARISON
# --------------------------------------------------

plt.figure(figsize=(10, 6))

for name, data in results.items():

    plt.plot(
        altitudes_km,
        data["thrust"],
        marker="o",
        linewidth=2,
        label=name
    )

plt.xlabel("Altitude (km)")
plt.ylabel("Thrust (N)")
plt.title(
    "Fixed-Nozzle Thrust vs. Altitude"
)
plt.legend()
plt.grid(True)
plt.tight_layout()


# --------------------------------------------------
# FIGURE 2: SPECIFIC IMPULSE COMPARISON
# --------------------------------------------------

plt.figure(figsize=(10, 6))

for name, data in results.items():

    plt.plot(
        altitudes_km,
        data["isp"],
        marker="o",
        linewidth=2,
        label=name
    )

plt.xlabel("Altitude (km)")
plt.ylabel("Specific Impulse (s)")
plt.title(
    "Fixed-Nozzle Isp vs. Altitude"
)
plt.legend()
plt.grid(True)
plt.tight_layout()


# --------------------------------------------------
# FIGURE 3: MEAN THRUST
# --------------------------------------------------

names = list(results.keys())

mean_thrusts = [
    results[name]["mean_thrust"]
    for name in names
]

plt.figure(figsize=(10, 6))

plt.bar(names, mean_thrusts)

plt.xlabel("Nozzle Configuration")
plt.ylabel("Mean Thrust (N)")
plt.title(
    "Fixed-Nozzle Mean Thrust Comparison"
)

plt.xticks(rotation=20, ha="right")
plt.grid(axis="y")
plt.tight_layout()


# --------------------------------------------------
# VERIFICATION
# --------------------------------------------------

assert all(
    np.all(data["thrust"] > 0)
    for data in results.values()
)

assert all(
    np.all(data["isp"] > 0)
    for data in results.values()
)

print("\nFixed-nozzle trade study verification: PASS")

plt.show()
