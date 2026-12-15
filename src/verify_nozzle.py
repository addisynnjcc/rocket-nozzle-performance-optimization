import numpy as np

from nozzle_cantera import (
    throat,
    exit_state,
    mass_flow,
    THROAT_AREA,
    exit_area
)

# Mass flow at the throat
mass_flow_throat = (
    throat["density"]
    * throat["velocity"]
    * THROAT_AREA
)

# Mass flow at the exit
mass_flow_exit = (
    exit_state["density"]
    * exit_state["velocity"]
    * exit_area
)

# Absolute and relative errors
absolute_error = abs(
    mass_flow_throat - mass_flow_exit
)

relative_error = (
    absolute_error / mass_flow_throat
) * 100

# Verification tolerance
TOLERANCE_PERCENT = 0.01

print("\nNozzle Mass Conservation Verification")
print("-" * 48)

print(f"Throat mass flow: {mass_flow_throat:.8f} kg/s")
print(f"Exit mass flow:   {mass_flow_exit:.8f} kg/s")

print(f"\nAbsolute error: {absolute_error:.10f} kg/s")
print(f"Relative error: {relative_error:.8f}%")

if relative_error < TOLERANCE_PERCENT:
    print("\nMass conservation: PASS")
else:
    print("\nMass conservation: FAIL")

# --------------------------------------------------
# CONSERVATION OF ENERGY
# --------------------------------------------------

from nozzle_cantera import h0

# Exit static enthalpy
exit_enthalpy = exit_state["enthalpy"]

# Exit kinetic energy per unit mass
exit_kinetic_energy = 0.5 * exit_state["velocity"]**2

# Total specific energy at nozzle exit
exit_total_energy = exit_enthalpy + exit_kinetic_energy

# Energy conservation errors
energy_absolute_error = abs(h0 - exit_total_energy)

energy_relative_error = (
    energy_absolute_error / abs(h0)
) * 100

ENERGY_TOLERANCE_PERCENT = 0.01

print("\nNozzle Energy Conservation Verification")
print("-" * 48)

print(f"Chamber stagnation enthalpy: {h0:.4f} J/kg")
print(f"Exit total specific energy:  {exit_total_energy:.4f} J/kg")

print(f"\nAbsolute error: {energy_absolute_error:.8f} J/kg")
print(f"Relative error: {energy_relative_error:.8f}%")

if energy_relative_error < ENERGY_TOLERANCE_PERCENT:
    print("\nEnergy conservation: PASS")
else:
    print("\nEnergy conservation: FAIL")

# --------------------------------------------------
# ISENTROPIC FLOW VERIFICATION
# --------------------------------------------------

from nozzle_cantera import (
    gas,
    s0,
    Y0,
    throat_pressure
)

original_state = gas.TDY

# Chamber stagnation entropy
chamber_entropy = s0

# Throat entropy
gas.TPY = (
    throat["temperature"],
    throat_pressure,
    Y0
)
throat_entropy = gas.entropy_mass

# Exit entropy
gas.TPY = (
    exit_state["temperature"],
    exit_state["pressure"],
    Y0
)
exit_entropy = gas.entropy_mass

# Restore original gas state
gas.TDY = original_state

# Entropy differences
throat_entropy_error = abs(
    throat_entropy - chamber_entropy
)

exit_entropy_error = abs(
    exit_entropy - chamber_entropy
)

# Absolute tolerance in J/(kg K)
ENTROPY_TOLERANCE = 0.01

print("\nIsentropic Flow Verification")
print("-" * 48)

print(f"Chamber entropy: {chamber_entropy:.6f} J/(kg K)")
print(f"Throat entropy:  {throat_entropy:.6f} J/(kg K)")
print(f"Exit entropy:    {exit_entropy:.6f} J/(kg K)")

print(f"\nThroat entropy error: {throat_entropy_error:.8f} J/(kg K)")
print(f"Exit entropy error:   {exit_entropy_error:.8f} J/(kg K)")

if (
    throat_entropy_error < ENTROPY_TOLERANCE
    and exit_entropy_error < ENTROPY_TOLERANCE
):
    print("\nIsentropic flow verification: PASS")
else:
    print("\nIsentropic flow verification: FAIL")

# --------------------------------------------------
# NUMERICAL SOLVER RESIDUALS
# --------------------------------------------------

from nozzle_cantera import (
    isentropic_state,
    EXPANSION_RATIO
)

# Recalculate throat and exit states
throat_check = isentropic_state(throat_pressure)
exit_check = isentropic_state(exit_state["pressure"])

# Throat residual: Mach number must equal 1
throat_mach_residual = abs(
    throat_check["mach"] - 1.0
)

# Exit residual: calculated mass flux must
# equal the required mass flux
target_exit_mass_flux = (
    mass_flow / (EXPANSION_RATIO * THROAT_AREA)
)

exit_mass_flux_residual = abs(
    exit_check["mass_flux"] - target_exit_mass_flux
)

# Relative exit mass flux residual
exit_relative_residual = (
    exit_mass_flux_residual / target_exit_mass_flux
)

# Numerical tolerances
MACH_TOLERANCE = 1e-6
MASS_FLUX_REL_TOLERANCE = 1e-6

print("\nNumerical Solver Verification")
print("-" * 48)

print(f"Throat Mach residual: {throat_mach_residual:.10e}")
print(f"Exit mass flux residual: {exit_mass_flux_residual:.10e} kg/(m^2 s)")
print(f"Exit relative residual: {exit_relative_residual:.10e}")

throat_pass = throat_mach_residual < MACH_TOLERANCE
exit_pass = exit_relative_residual < MASS_FLUX_REL_TOLERANCE

print(f"\nThroat solver: {'PASS' if throat_pass else 'FAIL'}")
print(f"Exit solver: {'PASS' if exit_pass else 'FAIL'}")

if throat_pass and exit_pass:
    print("\nNumerical solver verification: PASS")
else:
    print("\nNumerical solver verification: FAIL")
