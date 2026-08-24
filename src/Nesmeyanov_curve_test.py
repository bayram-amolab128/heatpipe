import numpy as np
import matplotlib.pyplot as plt

def lithium_vapor_pressure_pa(T):
    """
    Lithium vapor pressure from NIST Antoine relation.

    Parameters
    ----------
    T : float or array
        Temperature in Kelvin

    Returns
    -------
    P_pa : float or array
        Pressure in Pascal
    """
    A = 4.98831
    B = 7918.984
    C = -9.52

    log10P_bar = A - B / (T + C)
    P_bar = 10**log10P_bar
    P_pa = P_bar * 1.0e5
    return P_pa


# Temperature range in Celsius
T_C = np.linspace(0, 700, 400)

# Convert to Kelvin
T_K = T_C + 273.15

# Pressure in Pa
P_pa = lithium_vapor_pressure_pa(T_K)

# Convert Pa -> Torr -> mTorr
P_torr = P_pa / 133.322368
P_mTorr = P_torr * 1000.0

# Plot
plt.figure(figsize=(8, 6))
plt.plot(T_C, P_mTorr)
plt.yscale('log')

plt.xlabel('Temperature (°C)')
plt.ylabel('Lithium Vapor Pressure (mTorr)')
plt.title('Lithium Vapor Pressure vs Temperature')
plt.grid(True, which='both')

plt.tight_layout()
plt.show()