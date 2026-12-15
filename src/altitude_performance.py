import numpy as np
import matplotlib.pyplot as plt

from atmosphere import atmospheric_conditions
from nozzle_ideal import nozzle_exit_conditions
from nozzle_cantera import mass_flow, exit_state, exit_area

# Constants
G0 = 9.80665
EXPANSION_RATIO = 10.0

# Altitude range (km)
altitudes_km = np.linspace(0, 30, 301)

# Calculate nozzle exit conditions once
# Chamber conditions and geometry remain fixed.
ideal = nozzle_exit_conditions(EXPANSION_RATIO)

# Store performance results
ideal_thrust = []
ideal_isp = []
cantera_thrust = []
cantera_isp = []

for altitude_km in altitudes_km:

    # Ambient pressure from the atmosphere model
    _, p_ambient = atmospheric_conditions(altitude_km * 1000)

    # Ideal nozzle performance
    thrust_i = (
        ideal["mass_flow"] * ideal["velocity"]
        + (ideal["pressure"] - p_ambient) * ideal["exit_area"]
    )

    isp_i = thrust_i / (ideal["mass_flow"] * G0)

    # Cantera nozzle performance
    thrust_c = (
        mass_flow * exit_state["velocity"]
        + (exit_state["pressure"] - p_ambient) * exit_area
    )

    isp_c = thrust_c / (mass_flow * G0)

    ideal_thrust.append(thrust_i)
    ideal_isp.append(isp_i)
    cantera_thrust.append(thrust_c)
    cantera_isp.append(isp_c)

# Convert lists to NumPy arrays
ideal_thrust = np.array(ideal_thrust)
ideal_isp = np.array(ideal_isp)
cantera_thrust = np.array(cantera_thrust)
cantera_isp = np.array(cantera_isp)

# Print representative results
print("Altitude-Dependent Performance")
print("-" * 72)
print(
    f"{'Altitude':>10} {'Ideal Thrust':>15} "
    f"{'Cantera Thrust':>16} {'Ideal Isp':>12} {'Cantera Isp':>13}"
)
print(
    f"{'(km)':>10} {'(N)':>15} "
    f"{'(N)':>16} {'(s)':>12} {'(s)':>13}"
)
print("-" * 72)

for altitude in [0, 5, 10, 15, 20, 25, 30]:
    index = int(altitude * 10)

    print(
        f"{altitude:10.0f} "
        f"{ideal_thrust[index]:15.2f} "
        f"{cantera_thrust[index]:16.2f} "
        f"{ideal_isp[index]:12.2f} "
        f"{cantera_isp[index]:13.2f}"
    )

# Figure 1: Thrust versus altitude
plt.figure(figsize=(9, 5))
plt.plot(
    altitudes_km, ideal_thrust,
    label="Ideal Nozzle", linewidth=2
)
plt.plot(
    altitudes_km, cantera_thrust,
    label="Cantera Nozzle", linewidth=2, linestyle="--"
)
plt.xlabel("Geometric Altitude (km)")
plt.ylabel("Thrust (N)")
plt.title("Rocket Nozzle Thrust vs. Altitude")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Figure 2: Specific impulse versus altitude
plt.figure(figsize=(9, 5))
plt.plot(
    altitudes_km, ideal_isp,
    label="Ideal Nozzle", linewidth=2
)
plt.plot(
    altitudes_km, cantera_isp,
    label="Cantera Nozzle", linewidth=2, linestyle="--"
)
plt.xlabel("Geometric Altitude (km)")
plt.ylabel("Specific Impulse (s)")
plt.title("Rocket Nozzle Specific Impulse vs. Altitude")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Display both figures
plt.show()
