import numpy as np
from scipy.optimize import brentq

# Baseline operating parameters
CHAMBER_PRESSURE = 5.0e6       # Pa
CHAMBER_TEMPERATURE = 3400.0   # K

# Gas properties: replace with Phase 1 values if different
GAMMA = 1.22                   # Specific heat ratio
R_GAS = 355.0                  # J/(kg K)

# Nozzle geometry: verify against Phase 1
THROAT_AREA = 0.001            # m^2


def area_mach_relation(mach, gamma):
    """Calculate A/A* for a specified Mach number."""
    return (1.0 / mach) * (
        (2.0 / (gamma + 1.0)) *
        (1.0 + (gamma - 1.0) * mach**2 / 2.0)
    ) ** ((gamma + 1.0) / (2.0 * (gamma - 1.0)))


def exit_mach_number(expansion_ratio):
    """Solve for the supersonic exit Mach number."""
    if expansion_ratio <= 1.0:
        raise ValueError("Expansion ratio must exceed 1.")

    return brentq(
        lambda mach: area_mach_relation(mach, GAMMA)
        - expansion_ratio,
        1.000001,
        20.0
    )


def choked_mass_flow():
    """Calculate ideal choked mass flow rate."""
    return (
        CHAMBER_PRESSURE * THROAT_AREA
        / np.sqrt(CHAMBER_TEMPERATURE)
        * np.sqrt(GAMMA / R_GAS)
        * (2.0 / (GAMMA + 1.0))
        ** ((GAMMA + 1.0) / (2.0 * (GAMMA - 1.0)))
    )


def nozzle_exit_conditions(expansion_ratio):
    """Calculate ideal nozzle exit conditions."""
    mach = exit_mach_number(expansion_ratio)

    temperature = CHAMBER_TEMPERATURE / (
        1.0 + (GAMMA - 1.0) * mach**2 / 2.0
    )

    pressure = CHAMBER_PRESSURE * (
        temperature / CHAMBER_TEMPERATURE
    ) ** (GAMMA / (GAMMA - 1.0))

    velocity = mach * np.sqrt(
        GAMMA * R_GAS * temperature
    )

    return {
        "mach": mach,
        "temperature": temperature,
        "pressure": pressure,
        "velocity": velocity,
        "mass_flow": choked_mass_flow(),
        "exit_area": expansion_ratio * THROAT_AREA,
    }


if __name__ == "__main__":
    expansion_ratio = 10.0
    results = nozzle_exit_conditions(expansion_ratio)

    print("Ideal Rocket Nozzle Model")
    print("--------------------------------")
    print(f"Expansion ratio: {expansion_ratio:.2f}")
    print(f"Exit Mach number: {results['mach']:.4f}")
    print(f"Exit temperature: {results['temperature']:.2f} K")
    print(f"Exit pressure: {results['pressure']/1000:.2f} kPa")
    print(f"Exit velocity: {results['velocity']:.2f} m/s")
    print(f"Mass flow rate: {results['mass_flow']:.4f} kg/s")
