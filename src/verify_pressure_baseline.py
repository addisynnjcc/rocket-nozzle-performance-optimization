from nozzle_cantera_sweep import solve_cantera_nozzle
from chamber_pressure_sensitivity import nozzle_performance

# Identical operating conditions
expansion_ratio = 19.032646
chamber_pressure = 5.0e6

# Original Cantera model
original = solve_cantera_nozzle(expansion_ratio)

# Pressure sensitivity model
new_thrust, new_isp, new_mass_flow = nozzle_performance(
    chamber_pressure
)

print("\nBaseline Model Comparison")
print("-" * 55)

print(f"{'Parameter':<22}{'Original':>15}{'Sensitivity':>15}")

print(
    f"{'Thrust (N)':<22}"
    f"{original['thrust']:>15.2f}"
    f"{new_thrust:>15.2f}"
)

print(
    f"{'Isp (s)':<22}"
    f"{original['isp']:>15.2f}"
    f"{new_isp:>15.2f}"
)

print(
    f"{'Mass Flow (kg/s)':<22}"
    f"{original['mass_flow']:>15.4f}"
    f"{new_mass_flow:>15.4f}"
)

print("\nMODEL DIFFERENCES")

print(
    f"Thrust difference: "
    f"{new_thrust - original['thrust']:.4f} N"
)

print(
    f"Isp difference: "
    f"{new_isp - original['isp']:.4f} s"
)

print(
    f"Mass flow difference: "
    f"{new_mass_flow - original['mass_flow']:.6f} kg/s"
)