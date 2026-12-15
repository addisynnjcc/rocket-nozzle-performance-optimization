import numpy as np
import matplotlib.pyplot as plt
import cantera as ct

from scipy.optimize import brentq

# --------------------------------------------------
# BASELINE PARAMETERS
# --------------------------------------------------

CHAMBER_PRESSURE = 5.0e6
EXPANSION_RATIO = 19.032646

THROAT_AREA = 0.001
EXIT_AREA = EXPANSION_RATIO * THROAT_AREA

AMBIENT_PRESSURE = 101325.0
G0 = 9.80665

TEMPERATURES = np.array([
    3000, 3200, 3400, 3600, 3800
])

COMPOSITION = "H2O:0.70, CO2:0.30"


# --------------------------------------------------
# CANTERA NOZZLE MODEL
# --------------------------------------------------

def nozzle_performance(chamber_temperature):

    gas = ct.Solution("gri30.yaml")

    gas.TPX = (
        chamber_temperature,
        CHAMBER_PRESSURE,
        COMPOSITION
    )

    s0 = gas.entropy_mass
    h0 = gas.enthalpy_mass

    # ----------------------------------------------
    # THROAT CONDITIONS
    # ----------------------------------------------

    def throat_residual(pressure):

        gas.SP = s0, pressure

        velocity = np.sqrt(
            max(0.0, 2.0 * (h0 - gas.enthalpy_mass))
        )

        return velocity - gas.sound_speed

    p_throat = brentq(
        throat_residual,
        CHAMBER_PRESSURE * 0.01,
        CHAMBER_PRESSURE * 0.999
    )

    gas.SP = s0, p_throat

    mass_flow = (
        gas.density
        * gas.sound_speed
        * THROAT_AREA
    )

    # ----------------------------------------------
    # EXIT CONDITIONS
    # ----------------------------------------------

    def exit_residual(pressure):

        gas.SP = s0, pressure

        velocity = np.sqrt(
            max(0.0, 2.0 * (h0 - gas.enthalpy_mass))
        )

        return (
            gas.density
            * velocity
            * EXIT_AREA
            - mass_flow
        )

    p_exit = brentq(
        exit_residual,
        CHAMBER_PRESSURE * 1e-6,
        p_throat * 0.999
    )

    gas.SP = s0, p_exit

    exit_velocity = np.sqrt(
        2.0 * (h0 - gas.enthalpy_mass)
    )

    # ----------------------------------------------
    # PROPULSION PERFORMANCE
    # ----------------------------------------------

    thrust = (
        mass_flow * exit_velocity
        + (p_exit - AMBIENT_PRESSURE)
        * EXIT_AREA
    )

    isp = thrust / (mass_flow * G0)

    return thrust, isp, mass_flow


# --------------------------------------------------
# PARAMETRIC SWEEP
# --------------------------------------------------

thrust_values = []
isp_values = []
mass_flow_values = []

for temperature in TEMPERATURES:

    thrust, isp, mass_flow = nozzle_performance(
        temperature
    )

    thrust_values.append(thrust)
    isp_values.append(isp)
    mass_flow_values.append(mass_flow)


# --------------------------------------------------
# RESULTS TABLE
# --------------------------------------------------

print("\nChamber Temperature Sensitivity Analysis")
print("-" * 70)

print(
    f"{'Tc (K)':>10}"
    f"{'Thrust (N)':>15}"
    f"{'Isp (s)':>15}"
    f"{'Mass Flow (kg/s)':>20}"
)

for i, temperature in enumerate(TEMPERATURES):

    print(
        f"{temperature:>10.0f}"
        f"{thrust_values[i]:>15.2f}"
        f"{isp_values[i]:>15.2f}"
        f"{mass_flow_values[i]:>20.4f}"
    )


# --------------------------------------------------
# BASELINE VERIFICATION
# --------------------------------------------------

baseline_index = np.where(
    TEMPERATURES == 3400
)[0][0]

baseline_thrust = thrust_values[baseline_index]
baseline_isp = isp_values[baseline_index]
baseline_mass_flow = mass_flow_values[baseline_index]

print("\nBASELINE VERIFICATION")

print(f"Thrust: {baseline_thrust:.2f} N")
print(f"Specific impulse: {baseline_isp:.2f} s")
print(f"Mass flow rate: {baseline_mass_flow:.4f} kg/s")

assert np.isclose(
    baseline_thrust, 7262.17, atol=0.1
)

assert np.isclose(
    baseline_isp, 241.64, atol=0.1
)

assert np.isclose(
    baseline_mass_flow, 3.0647, atol=0.001
)

print("Baseline verification: PASS")


# --------------------------------------------------
# PLOTS
# --------------------------------------------------

fig, axes = plt.subplots(
    3, 1, figsize=(9, 12)
)

axes[0].plot(
    TEMPERATURES,
    thrust_values,
    marker="o"
)
axes[0].set_title(
    "Thrust vs. Chamber Temperature"
)
axes[0].set_xlabel("Chamber Temperature (K)")
axes[0].set_ylabel("Thrust (N)")
axes[0].grid(True)

axes[1].plot(
    TEMPERATURES,
    isp_values,
    marker="o"
)
axes[1].set_title(
    "Specific Impulse vs. Chamber Temperature"
)
axes[1].set_xlabel("Chamber Temperature (K)")
axes[1].set_ylabel("Specific Impulse (s)")
axes[1].grid(True)

axes[2].plot(
    TEMPERATURES,
    mass_flow_values,
    marker="o"
)
axes[2].set_title(
    "Mass Flow Rate vs. Chamber Temperature"
)
axes[2].set_xlabel("Chamber Temperature (K)")
axes[2].set_ylabel("Mass Flow Rate (kg/s)")
axes[2].grid(True)

fig.subplots_adjust(hspace=0.65)


# --------------------------------------------------
# PHYSICAL VERIFICATION
# --------------------------------------------------

assert np.all(np.array(thrust_values) > 0)
assert np.all(np.array(isp_values) > 0)
assert np.all(np.array(mass_flow_values) > 0)

print("\nTemperature sensitivity verification: PASS")

plt.show()
