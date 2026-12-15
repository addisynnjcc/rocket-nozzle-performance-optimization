import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar, brentq

from atmosphere import atmospheric_conditions
from nozzle_ideal import nozzle_exit_conditions
from nozzle_cantera_sweep import solve_cantera_nozzle


# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

G0 = 9.80665
LOWER_BOUND = 5.0
UPPER_BOUND = 40.0

_, ambient_pressure = atmospheric_conditions(0.0)


# --------------------------------------------------
# IDEAL NOZZLE PERFORMANCE
# --------------------------------------------------

def ideal_performance(expansion_ratio):

    state = nozzle_exit_conditions(expansion_ratio)

    thrust = (
        state["mass_flow"] * state["velocity"]
        + (state["pressure"] - ambient_pressure)
        * state["exit_area"]
    )

    isp = thrust / (state["mass_flow"] * G0)

    return {
        "expansion_ratio": expansion_ratio,
        "thrust": thrust,
        "isp": isp,
        "exit_pressure": state["pressure"],
        "exit_mach": state["mach"]
    }


# --------------------------------------------------
# OPTIMIZE BOTH MODELS
# --------------------------------------------------

ideal_opt = minimize_scalar(
    lambda e: -ideal_performance(e)["thrust"],
    bounds=(LOWER_BOUND, UPPER_BOUND),
    method="bounded",
    options={"xatol": 1e-8}
)

cantera_opt = minimize_scalar(
    lambda e: -solve_cantera_nozzle(e)["thrust"],
    bounds=(LOWER_BOUND, UPPER_BOUND),
    method="bounded",
    options={"xatol": 1e-8}
)

if not (ideal_opt.success and cantera_opt.success):
    raise RuntimeError("One or both optimizations failed.")

ideal_best = ideal_performance(ideal_opt.x)
cantera_best = solve_cantera_nozzle(cantera_opt.x)


# --------------------------------------------------
# INDEPENDENT PRESSURE-MATCHING CHECK
# --------------------------------------------------

ideal_pressure_ratio = brentq(
    lambda e: ideal_performance(e)["exit_pressure"]
    - ambient_pressure,
    LOWER_BOUND,
    UPPER_BOUND
)

cantera_pressure_ratio = brentq(
    lambda e: solve_cantera_nozzle(e)["exit_pressure"]
    - ambient_pressure,
    LOWER_BOUND,
    UPPER_BOUND
)


# --------------------------------------------------
# PRINT RESULTS
# --------------------------------------------------

print("\nOptimized Nozzle Comparison")
print("-" * 62)

print(
    f"{'Parameter':<25}"
    f"{'Ideal':>17}"
    f"{'Cantera':>17}"
)

print("-" * 62)

for label, key, fmt in [
    ("Expansion ratio", "expansion_ratio", ".6f"),
    ("Thrust (N)", "thrust", ".2f"),
    ("Specific impulse (s)", "isp", ".2f"),
    ("Exit Mach number", "exit_mach", ".4f")
]:
    print(
        f"{label:<25}"
        f"{format(ideal_best[key], fmt):>17}"
        f"{format(cantera_best[key], fmt):>17}"
    )

print(
    f"{'Exit pressure (kPa)':<25}"
    f"{ideal_best['exit_pressure']/1000:>17.4f}"
    f"{cantera_best['exit_pressure']/1000:>17.4f}"
)

print("\nPRESSURE-MATCHING VERIFICATION")

print(f"Ideal pressure-matched ratio: {ideal_pressure_ratio:.6f}")
print(f"Cantera pressure-matched ratio: {cantera_pressure_ratio:.6f}")

print(
    f"Ideal optimum difference: "
    f"{abs(ideal_opt.x - ideal_pressure_ratio):.8f}"
)

print(
    f"Cantera optimum difference: "
    f"{abs(cantera_opt.x - cantera_pressure_ratio):.8f}"
)


# --------------------------------------------------
# PERFORMANCE CURVES
# --------------------------------------------------

ratios = np.linspace(LOWER_BOUND, UPPER_BOUND, 141)

ideal_thrust = np.array([
    ideal_performance(e)["thrust"] for e in ratios
])

cantera_thrust = np.array([
    solve_cantera_nozzle(e)["thrust"] for e in ratios
])

ideal_isp = np.array([
    ideal_performance(e)["isp"] for e in ratios
])

cantera_isp = np.array([
    solve_cantera_nozzle(e)["isp"] for e in ratios
])


# Figure 1 - Thrust comparison
plt.figure(figsize=(9, 5))

plt.plot(
    ratios, ideal_thrust,
    label="Ideal Nozzle", linewidth=2
)

plt.plot(
    ratios, cantera_thrust,
    label="Cantera Nozzle", linewidth=2,
    linestyle="--"
)

plt.scatter(
    [ideal_opt.x, cantera_opt.x],
    [ideal_best["thrust"], cantera_best["thrust"]],
    color="black", zorder=5, label="Optimized Points"
)

plt.xlabel("Expansion Ratio (Ae/At)")
plt.ylabel("Thrust (N)")
plt.title("Optimized Nozzle Thrust Comparison")
plt.legend()
plt.grid(True)
plt.tight_layout()


# Figure 2 - Specific impulse comparison
plt.figure(figsize=(9, 5))

plt.plot(
    ratios, ideal_isp,
    label="Ideal Nozzle", linewidth=2
)

plt.plot(
    ratios, cantera_isp,
    label="Cantera Nozzle", linewidth=2,
    linestyle="--"
)

plt.scatter(
    [ideal_opt.x, cantera_opt.x],
    [ideal_best["isp"], cantera_best["isp"]],
    color="black", zorder=5, label="Optimized Points"
)

plt.xlabel("Expansion Ratio (Ae/At)")
plt.ylabel("Specific Impulse (s)")
plt.title("Optimized Nozzle Isp Comparison")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.show()