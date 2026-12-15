
"""
Assumptions:
- Steady, one-dimensional flow
- Adiabatic and reversible expansion
- Ideal-gas mixture
- Fixed gas composition
- Sonic throat
- Supersonic exit solution
"""

import numpy as np
import cantera as ct
from scipy.optimize import brentq


# --------------------------------------------------
# BASELINE OPERATING PARAMETERS
# --------------------------------------------------

CHAMBER_PRESSURE = 5.0e6       # Pa
CHAMBER_TEMPERATURE = 3400.0   # K
THROAT_AREA = 0.001            # m^2
EXPANSION_RATIO = 10.0

GAS_COMPOSITION = "H2O:0.70, CO2:0.30"


# --------------------------------------------------
# INITIALIZE CANTERA GAS MODEL
# --------------------------------------------------

gas = ct.Solution("gri30.yaml")

gas.TPX = (
    CHAMBER_TEMPERATURE,
    CHAMBER_PRESSURE,
    GAS_COMPOSITION
)

# Chamber stagnation properties
h0 = gas.enthalpy_mass
s0 = gas.entropy_mass
P0 = gas.P

# Frozen species mass fractions
Y0 = gas.Y.copy()


# --------------------------------------------------
# ISENTROPIC STATE CALCULATION
# --------------------------------------------------

def isentropic_state(pressure):
    """
    Calculate gas properties at a specified pressure
    while maintaining chamber entropy and composition.
    """

    gas.SPY = s0, pressure, Y0

    h = gas.enthalpy_mass
    rho = gas.density

    # Energy equation
    velocity_squared = 2.0 * (h0 - h)

    if velocity_squared < -1e-6:
        raise ValueError("Negative velocity squared.")

    velocity = np.sqrt(max(velocity_squared, 0.0))

    # Frozen-composition ideal-gas sound speed
    gamma = gas.cp_mass / gas.cv_mass
    sound_speed = np.sqrt(
        gamma * (ct.gas_constant / gas.mean_molecular_weight) * gas.T
    )

    mach = velocity / sound_speed

    return {
        "pressure": gas.P,
        "temperature": gas.T,
        "density": rho,
        "enthalpy": h,
        "velocity": velocity,
        "sound_speed": sound_speed,
        "mach": mach,
        "mass_flux": rho * velocity
    }


# --------------------------------------------------
# SOLVE SONIC THROAT CONDITIONS
# --------------------------------------------------

def throat_residual(pressure):
    state = isentropic_state(pressure)
    return state["mach"] - 1.0


throat_pressure = brentq(
    throat_residual,
    0.01 * P0,
    0.999 * P0
)

throat = isentropic_state(throat_pressure)

mass_flow = throat["mass_flux"] * THROAT_AREA


# --------------------------------------------------
# SOLVE SUPERSONIC EXIT CONDITIONS
# --------------------------------------------------

exit_area = EXPANSION_RATIO * THROAT_AREA

target_mass_flux = mass_flow / exit_area


def exit_residual(pressure):
    state = isentropic_state(pressure)

    return state["mass_flux"] - target_mass_flux


# Select the low-pressure, supersonic branch
exit_pressure = brentq(
    exit_residual,
    1.0,
    0.999 * throat_pressure
)

exit_state = isentropic_state(exit_pressure)


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

print("Cantera Isentropic Nozzle Model")
print("--------------------------------------")

print(f"Expansion ratio: {EXPANSION_RATIO:.2f}")

print("\nTHROAT CONDITIONS")
print(f"Throat pressure: {throat['pressure']/1000:.2f} kPa")
print(f"Throat temperature: {throat['temperature']:.2f} K")
print(f"Throat Mach number: {throat['mach']:.4f}")
print(f"Mass flow rate: {mass_flow:.4f} kg/s")

print("\nEXIT CONDITIONS")
print(f"Exit Mach number: {exit_state['mach']:.4f}")
print(f"Exit temperature: {exit_state['temperature']:.2f} K")
print(f"Exit pressure: {exit_state['pressure']/1000:.2f} kPa")
print(f"Exit velocity: {exit_state['velocity']:.2f} m/s")

print("\nMODEL CHECKS")
print(f"Exit Mach > 1: {exit_state['mach'] > 1.0}")
print(f"Exit pressure < throat pressure: "
      f"{exit_state['pressure'] < throat_pressure}")
print(f"Exit temperature < chamber temperature: "
      f"{exit_state['temperature'] < CHAMBER_TEMPERATURE}")

