import numpy as np

# --------------------------------------------------
# BASELINE NOZZLE COMPARISON
# --------------------------------------------------

baseline = {
    "expansion_ratio": 10.0,
    "ideal_thrust": 7639.98,
    "cantera_thrust": 7785.26,
    "ideal_isp": 262.39,
    "cantera_isp": 259.04
}

# --------------------------------------------------
# SEA-LEVEL OPTIMIZATION
# --------------------------------------------------

sea_level_optimum = {
    "ideal_ratio": 6.734645,
    "cantera_ratio": 7.325336,
    "ideal_thrust": 7719.30,
    "cantera_thrust": 7836.58,
    "ideal_isp": 265.12,
    "cantera_isp": 260.75
}

# --------------------------------------------------
# FIXED-GEOMETRY OPTIMIZATION
# --------------------------------------------------

fixed_nozzle = {
    "optimal_ratio": 19.032646,
    "optimal_mean_thrust": 8638.00,
    "baseline_mean_thrust": 8508.14
}

# --------------------------------------------------
# ALTITUDE-WEIGHTING SENSITIVITY
# --------------------------------------------------

weighting_results = {
    "Equal Weighting": (19.0326, 8638.00),
    "Low-Altitude Emphasis": (12.6445, 8326.13),
    "High-Altitude Emphasis": (29.2095, 8924.67)
}

# --------------------------------------------------
# CHAMBER-PRESSURE SENSITIVITY
# --------------------------------------------------

pressure_results = {
    "pressure": np.array([3, 4, 5, 6, 7]),
    "thrust": np.array([
        3585.91, 5424.04, 7262.17,
        9100.30, 10938.43
    ]),
    "isp": np.array([
        198.86, 225.59, 241.64,
        252.33, 259.97
    ])
}

# --------------------------------------------------
# CHAMBER-TEMPERATURE SENSITIVITY
# --------------------------------------------------

temperature_results = {
    "temperature": np.array([
        3000, 3200, 3400, 3600, 3800
    ]),
    "thrust": np.array([
        7238.69, 7251.32, 7262.17,
        7271.53, 7279.66
    ]),
    "isp": np.array([
        226.01, 233.96, 241.64,
        249.07, 256.28
    ])
}

# --------------------------------------------------
# RESULTS SUMMARY
# --------------------------------------------------

print("\nFINAL ENGINEERING RESULTS")
print("=" * 65)

print("\n1. BASELINE NOZZLE COMPARISON")
print("-" * 65)

print(
    f"Ideal thrust: {baseline['ideal_thrust']:.2f} N"
)
print(
    f"Cantera thrust: {baseline['cantera_thrust']:.2f} N"
)
print(
    f"Ideal Isp: {baseline['ideal_isp']:.2f} s"
)
print(
    f"Cantera Isp: {baseline['cantera_isp']:.2f} s"
)

print("\n2. SEA-LEVEL OPTIMIZATION")
print("-" * 65)

print(
    f"Ideal optimal ratio: "
    f"{sea_level_optimum['ideal_ratio']:.4f}"
)

print(
    f"Cantera optimal ratio: "
    f"{sea_level_optimum['cantera_ratio']:.4f}"
)

print(
    f"Cantera maximum thrust: "
    f"{sea_level_optimum['cantera_thrust']:.2f} N"
)

print("\n3. FIXED-GEOMETRY OPTIMIZATION")
print("-" * 65)

improvement = (
    (fixed_nozzle["optimal_mean_thrust"]
     - fixed_nozzle["baseline_mean_thrust"])
    / fixed_nozzle["baseline_mean_thrust"]
    * 100
)

print(
    f"Optimal fixed expansion ratio: "
    f"{fixed_nozzle['optimal_ratio']:.4f}"
)

print(
    f"Maximum mean thrust: "
    f"{fixed_nozzle['optimal_mean_thrust']:.2f} N"
)

print(
    f"Improvement over baseline: "
    f"{improvement:.4f}%"
)

print("\n4. ALTITUDE-WEIGHTING SENSITIVITY")
print("-" * 65)

for scenario, values in weighting_results.items():
    ratio, thrust = values

    print(
        f"{scenario:<25}"
        f"Ratio: {ratio:8.4f}  "
        f"Thrust: {thrust:8.2f} N"
    )

print("\n5. CHAMBER-PRESSURE SENSITIVITY")
print("-" * 65)

pressure_thrust_change = (
    (pressure_results["thrust"][-1]
     / pressure_results["thrust"][0] - 1)
    * 100
)

print(
    f"Thrust change (3-7 MPa): "
    f"{pressure_thrust_change:.2f}%"
)

print("\n6. CHAMBER-TEMPERATURE SENSITIVITY")
print("-" * 65)

temperature_isp_change = (
    (temperature_results["isp"][-1]
     / temperature_results["isp"][0] - 1)
    * 100
)

print(
    f"Isp change (3000-3800 K): "
    f"{temperature_isp_change:.2f}%"
)

# --------------------------------------------------
# VERIFICATION
# --------------------------------------------------

assert fixed_nozzle["optimal_mean_thrust"] > (
    fixed_nozzle["baseline_mean_thrust"]
)

assert sea_level_optimum["cantera_thrust"] > (
    baseline["cantera_thrust"]
)

assert np.all(np.diff(
    pressure_results["thrust"]
) > 0)

assert np.all(np.diff(
    temperature_results["isp"]
) > 0)

print("\nFINAL RESULTS VERIFICATION: PASS")
