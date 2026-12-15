from atmosphere import atmospheric_conditions
from nozzle_ideal import nozzle_exit_conditions

from nozzle_cantera import (
    mass_flow,
    exit_state,
    exit_area
)

G0 = 9.80665
EXPANSION_RATIO = 10.0

def calculate_performance(m_dot, velocity, p_exit, area_exit, p_ambient):
    """Calculate thrust and specific impulse."""

    thrust = (
        m_dot * velocity
        + (p_exit - p_ambient) * area_exit
    )

    isp = thrust / (m_dot * G0)

    return thrust, isp

# Sea-level atmospheric pressure
_, p_ambient = atmospheric_conditions(0.0)

# Ideal nozzle
ideal = nozzle_exit_conditions(EXPANSION_RATIO)

ideal_thrust, ideal_isp = calculate_performance(
    ideal["mass_flow"],
    ideal["velocity"],
    ideal["pressure"],
    ideal["exit_area"],
    p_ambient
)

# Cantera nozzle
cantera_thrust, cantera_isp = calculate_performance(
    mass_flow,
    exit_state["velocity"],
    exit_state["pressure"],
    exit_area,
    p_ambient
)

print("\nPropulsion Performance Comparison")
print("----------------------------------------")
print(f"Altitude: 0 km")
print(f"Expansion ratio: {EXPANSION_RATIO:.2f}")

print("\nIDEAL NOZZLE")
print(f"Thrust: {ideal_thrust:.2f} N")
print(f"Specific impulse: {ideal_isp:.2f} s")

print("\nCANTERA NOZZLE")
print(f"Thrust: {cantera_thrust:.2f} N")
print(f"Specific impulse: {cantera_isp:.2f} s")

print("\nMODEL COMPARISON")
print(f"Thrust difference: {cantera_thrust - ideal_thrust:.2f} N")
print(f"Isp difference: {cantera_isp - ideal_isp:.2f} s")
