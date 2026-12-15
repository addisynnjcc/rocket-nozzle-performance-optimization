import numpy as np

# Physical constants
G0 = 9.80665          # Standard gravity (m/s^2)
R_AIR = 287.05287     # Specific gas constant for air (J/kg/K)
EARTH_RADIUS = 6356766.0  # Effective Earth radius (m)

# Standard atmosphere layer definitions
# Geopotential altitude (m), base temperature (K),
# and temperature lapse rate (K/m).
LAYERS = [
    (0.0, 288.15, -0.0065),
    (11000.0, 216.65, 0.0),
    (20000.0, 216.65, 0.0010),
    (32000.0, 228.65, 0.0028),
]


def atmospheric_conditions(altitude_m):
    """
    Calculate atmospheric temperature and pressure.

    Parameters
    ----------
    altitude_m : float
        Geometric altitude in meters (0 to 30000 m).

    Returns
    -------
    temperature : float
        Atmospheric temperature in K.
    pressure : float
        Atmospheric pressure in Pa.
    """

    if not np.isfinite(altitude_m) or not 0 <= altitude_m <= 30000:
        raise ValueError("Altitude must be between 0 and 30000 m.")

    # Convert geometric altitude to geopotential altitude
    h = EARTH_RADIUS * altitude_m / (EARTH_RADIUS + altitude_m)

    # Initial sea-level conditions
    base_pressure = 101325.0

    for i in range(len(LAYERS) - 1):
        h_base, t_base, lapse_rate = LAYERS[i]
        h_next = LAYERS[i + 1][0]

        h_target = min(h, h_next)
        delta_h = h_target - h_base

        if lapse_rate == 0.0:
            temperature = t_base
            pressure = base_pressure * np.exp(
                -G0 * delta_h / (R_AIR * t_base)
            )
        else:
            temperature = t_base + lapse_rate * delta_h
            pressure = base_pressure * (
                temperature / t_base
            ) ** (-G0 / (R_AIR * lapse_rate))

        if h <= h_next:
            return temperature, pressure

        base_pressure = pressure

    raise RuntimeError("Atmospheric layer calculation failed.")


if __name__ == "__main__":

    print("Standard Atmosphere Model")
    print("-" * 48)
    print(f"{'Altitude (km)':>15} {'Temp (K)':>12} {'Pressure (kPa)':>16}")
    print("-" * 48)

    for altitude_km in [0, 5, 10, 15, 20, 25, 30]:
        temperature, pressure = atmospheric_conditions(
            altitude_km * 1000
        )

        print(
            f"{altitude_km:15.0f} "
            f"{temperature:12.2f} "
            f"{pressure / 1000:16.3f}"
        )