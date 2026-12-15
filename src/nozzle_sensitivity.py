import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar

from atmosphere import atmospheric_conditions
from nozzle_cantera_sweep import solve_cantera_nozzle


# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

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
# ALTITUDE WEIGHTING SCENARIOS
# --------------------------------------------------

scenarios = {
    "Equal Weighting": np.ones(7),
    "Low-Altitude Emphasis": np.array(
        [4, 3, 2, 1, 1, 1, 1]
    ),
    "High-Altitude Emphasis": np.array(
        [1, 1, 1, 1, 2, 3, 4]
    ),
}

for name in scenarios:
    scenarios[name] = (
        scenarios[name] / np.sum(scenarios[name])
    )


# --------------------------------------------------
# NOZZLE PERFORMANCE
# --------------------------------------------------

def thrust_at_altitude(ratio, ambient_pressure):

    state = solve_cantera_nozzle(ratio)

    exit_area = ratio * THROAT_AREA

    return (
        state["thrust"]
        + (sea_level_pressure - ambient_pressure)
        * exit_area
    )


def weighted_thrust(ratio, weights):

    thrust_values = np.array([
        thrust_at_altitude(ratio, pressure)
        for pressure in ambient_pressures
    ])

    return np.sum(weights * thrust_values)


# --------------------------------------------------
# OPTIMIZATION
# --------------------------------------------------

results = {}

print("\nAltitude-Weighting Sensitivity Analysis")
print("-" * 65)

print(
    f"{'Scenario':<26}"
    f"{'Optimal Ratio':>16}"
    f"{'Weighted Thrust (N)':>22}"
)

for name, weights in scenarios.items():

    result = minimize_scalar(
        lambda ratio: -weighted_thrust(
            ratio, weights
        ),
        bounds=(LOWER_BOUND, UPPER_BOUND),
        method="bounded"
    )

    if not result.success:
        raise RuntimeError(
            f"Optimization failed: {name}"
        )

    results[name] = {
        "ratio": result.x,
        "thrust": -result.fun,
    }

    print(
        f"{name:<26}"
        f"{result.x:>16.4f}"
        f"{-result.fun:>22.2f}"
    )


# --------------------------------------------------
# PLOT RESULTS
# --------------------------------------------------

ratios = np.linspace(5, 40, 141)

plt.figure(figsize=(10, 6))

for name, weights in scenarios.items():

    thrust_curve = [
        weighted_thrust(ratio, weights)
        for ratio in ratios
    ]

    plt.plot(
        ratios,
        thrust_curve,
        linewidth=2,
        label=name
    )

    plt.scatter(
        results[name]["ratio"],
        results[name]["thrust"],
        s=65,
        zorder=5
    )

plt.xlabel("Expansion Ratio (Ae/At)")
plt.ylabel("Weighted Mean Thrust (N)")

plt.title(
    "Altitude-Weighting Sensitivity"
)

plt.grid(True)
plt.legend()
plt.tight_layout()


# --------------------------------------------------
# VERIFICATION
# --------------------------------------------------

equal_ratio = results["Equal Weighting"]["ratio"]
low_ratio = results["Low-Altitude Emphasis"]["ratio"]
high_ratio = results["High-Altitude Emphasis"]["ratio"]

assert abs(equal_ratio - 19.032646) < 0.1

assert low_ratio < equal_ratio
assert high_ratio > equal_ratio

print("\nSensitivity verification: PASS")

plt.show()
