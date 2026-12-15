import numpy as np
import matplotlib.pyplot as plt

from atmosphere import atmospheric_conditions

# Test altitudes in geometric meters
altitudes_km = np.linspace(0, 30, 301)

temperatures = []
pressures = []

for altitude in altitudes_km:
    T, P = atmospheric_conditions(altitude * 1000)
    temperatures.append(T)
    pressures.append(P / 1000)

temperatures = np.array(temperatures)
pressures = np.array(pressures)

# Basic physical verification checks
assert np.isclose(pressures[0], 101.325, atol=0.001)
assert np.isclose(temperatures[0], 288.15, atol=0.01)
assert np.all(pressures > 0)
assert np.all(np.diff(pressures) < 0)

print("Atmospheric Model Verification")
print("-------------------------------------")
print("Sea-level pressure: PASS")
print("Sea-level temperature: PASS")
print("Positive atmospheric pressure: PASS")
print("Pressure decreases with altitude: PASS")
print("All preliminary verification checks passed!")

# Pressure plot
plt.figure(figsize=(9, 5))
plt.plot(altitudes_km, pressures, linewidth=2)

plt.xlabel("Geometric Altitude (km)")
plt.ylabel("Atmospheric Pressure (kPa)")
plt.title("Atmospheric Pressure vs. Altitude")
plt.grid(True)
plt.tight_layout()
plt.show()

# Temperature plot
plt.figure(figsize=(9, 5))
plt.plot(altitudes_km, temperatures, linewidth=2)

plt.xlabel("Geometric Altitude (km)")
plt.ylabel("Atmospheric Temperature (K)")
plt.title("Atmospheric Temperature vs. Altitude")
plt.grid(True)
plt.tight_layout()
plt.show()