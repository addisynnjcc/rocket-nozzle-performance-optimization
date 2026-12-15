import numpy as np
import matplotlib.pyplot as plt
import cantera as ct

from scipy.optimize import brentq

# ---------------------------------------
# BASELINE PARAMETERS
# ---------------------------------------

T0 = 3400.0
EXPANSION_RATIO = 19.032646
THROAT_AREA = 0.001
EXIT_AREA = EXPANSION_RATIO * THROAT_AREA

AMBIENT_PRESSURE = 101325.0
G0 = 9.80665

PRESSURES_MPA = np.array([3, 4, 5, 6, 7])

COMPOSITION = "H2O:0.70, CO2:0.30"


# ---------------------------------------
# CANTERA NOZZLE MODEL
# ---------------------------------------

def nozzle_performance(chamber_pressure):

    gas = ct.Solution("gri30.yaml")

    gas.TPX = (
        T0,
        chamber_pressure,
        COMPOSITION
    )

    s0 = gas.entropy_mass
    h0 = gas.enthalpy_mass

    # Choked throat: velocity equals sound speed
    def throat_residual(pressure):

        gas.SP = s0, pressure

        velocity = np.sqrt(
            max(0.0, 2.0 * (h0 - gas.enthalpy_mass))
        )

        return velocity - gas.sound_speed

    p_throat = brentq(
        throat_residual,
        chamber_pressure * 0.01,
        chamber_pressure * 0.999
    )

    gas.SP = s0, p_throat

    rho_throat = gas.density
    a_throat = gas.sound_speed

    mass_flow = (
        rho_throat * a_throat * THROAT_AREA
    )

    # Supersonic exit solution
    def exit_residual(pressure):

        gas.SP = s0, pressure

        velocity = np.sqrt(
            max(0.0, 2.0 * (h0 - gas.enthalpy_mass))
        )

        return (
            gas.density * velocity * EXIT_AREA
            - mass_flow
        )

    p_exit = brentq(
        exit_residual,
        chamber_pressure * 1e-6,
        p_throat * 0.999
    )

    gas.SP = s0, p_exit

    exit_velocity = np.sqrt(
        2.0 * (h0 - gas.enthalpy_mass)
    )

    thrust = (
        mass_flow * exit_velocity
        + (p_exit - AMBIENT_PRESSURE) * EXIT_AREA
    )

    isp = thrust / (mass_flow * G0)

    return thrust, isp, mass_flow


# ---------------------------------------
# PARAMETRIC SWEEP
# ---------------------------------------

thrust_values = []
isp_values = []
mass_flow_values = []

for pressure_mpa in PRESSURES_MPA:

    thrust, isp, mass_flow = nozzle_performance(
        pressure_mpa * 1e6
    )

    thrust_values.append(thrust)
    isp_values.append(isp)
    mass_flow_values.append(mass_flow)


# ---------------------------------------
# RESULTS TABLE
# ---------------------------------------

print("\nChamber Pressure Sensitivity Analysis")
print("-" * 65)

print(
    f"{'Pc (MPa)':>10}"
    f"{'Thrust (N)':>15}"
    f"{'Isp (s)':>15}"
    f"{'Mass Flow (kg/s)':>20}"
)

for i, pressure in enumerate(PRESSURES_MPA):

    print(
        f"{pressure:>10.2f}"
        f"{thrust_values[i]:>15.2f}"
        f"{isp_values[i]:>15.2f}"
        f"{mass_flow_values[i]:>20.4f}"
    )


# ---------------------------------------
# PLOTS
# ---------------------------------------

fig, axes = plt.subplots(3, 1, figsize=(9, 12))

axes[0].plot(
    PRESSURES_MPA,
    thrust_values,
    marker="o"
)
axes[0].set_ylabel("Thrust (N)")
axes[0].set_title("Thrust vs. Chamber Pressure")
axes[0].grid(True)

axes[1].plot(
    PRESSURES_MPA,
    isp_values,
    marker="o"
)
axes[1].set_ylabel("Specific Impulse (s)")
axes[1].set_title(
    "Specific Impulse vs. Chamber Pressure"
)
axes[1].grid(True)

axes[2].plot(
    PRESSURES_MPA,
    mass_flow_values,
    marker="o"
)
axes[2].set_xlabel("Chamber Pressure (MPa)")
axes[2].set_ylabel("Mass Flow Rate (kg/s)")
axes[2].set_title(
    "Mass Flow Rate vs. Chamber Pressure"
)
axes[2].grid(True)

fig.subplots_adjust(hspace=0.65)

# ---------------------------------------
# VERIFICATION
# ---------------------------------------

assert all(
    np.diff(thrust_values) > 0
), "Thrust did not increase monotonically."

assert all(
    np.diff(mass_flow_values) > 0
), "Mass flow did not increase monotonically."

assert all(
    np.array(isp_values) > 0
), "Nonpositive specific impulse detected."

print("\nChamber pressure sensitivity verification: PASS")

plt.show()
