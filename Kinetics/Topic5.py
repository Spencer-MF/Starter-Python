import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# GIVENs

P_TOTAL = 2.4 
RHO = 2137           
PHI = 0.4             

F_EB0 = 0.00344        
V_FINAL = 10.0         

CP = {
    "EB": 299.0,
    "ST": 273.0,
    "H2": 30.0,
    "BZ": 201.0,
    "ETH": 90.0,
    "TOL": 249.0,
    "CH4": 68.0,
    "STEAM": 40.0
}

DH1 = 118000.0
DH2 = 105200.0
DH3 = -53900.0

b1 = -17.34
b2 = -1.302e4
b3 = 5.051
b4 = -2.314e-10
b5 = 1.302e-6
b6 = -4.931e-3

# EQUILIBRIUM CONSTANT

def kp1(T):
    return np.exp(
        b1 + b2 / T + b3 * np.log(T) + (((b4 * T + b5) * T + b6) * T)
    )

def styrene_odes(V, Y):
    """
    State vector:
    Y = [F_EB, F_ST, F_H2, F_BZ, F_ETH, F_TOL, F_CH4, F_STEAM, T]
    Units of flow: kmol/s
    Units of T: K
    """

    F_EB, F_ST, F_H2, F_BZ, F_ETH, F_TOL, F_CH4, F_STEAM, T = Y

    F_EB = max(F_EB, 0.0)
    F_ST = max(F_ST, 0.0)
    F_H2 = max(F_H2, 0.0)
    F_BZ = max(F_BZ, 0.0)
    F_ETH = max(F_ETH, 0.0)
    F_TOL = max(F_TOL, 0.0)
    F_CH4 = max(F_CH4, 0.0)
    F_STEAM = max(F_STEAM, 0.0)

    F_TOTAL = F_EB + F_ST + F_H2 + F_BZ + F_ETH + F_TOL + F_CH4 + F_STEAM

    P_EB = (F_EB / F_TOTAL) * P_TOTAL
    P_ST = (F_ST / F_TOTAL) * P_TOTAL
    P_H2 = (F_H2 / F_TOTAL) * P_TOTAL

    r1 = RHO * (1 - PHI) * np.exp(-0.08539 - 10925.0 / T) * (
        P_EB - (P_ST * P_H2) / kp1(T)
    )

    r2 = RHO * (1 - PHI) * np.exp(13.2392 - 25000.0 / T) * P_EB

    r3 = RHO * (1 - PHI) * np.exp(0.2961 - 11000.0 / T) * P_EB * P_H2

    dF_EB_dV = -r1 - r2 - r3
    dF_ST_dV = r1
    dF_H2_dV = r1 - r3
    dF_BZ_dV = r2
    dF_ETH_dV = r2
    dF_TOL_dV = r3
    dF_CH4_dV = r3
    dF_STEAM_dV = 0.0

    cp_total = (
        F_EB * CP["EB"] + F_ST * CP["ST"] + F_H2 * CP["H2"] + F_BZ * CP["BZ"] + 
        F_ETH * CP["ETH"] + F_TOL * CP["TOL"] + F_CH4 * CP["CH4"] + F_STEAM * CP["STEAM"]
    )

    dT_dV = (-DH1 * r1 - DH2 * r2 - DH3 * r3) / cp_total

    return [
        dF_EB_dV, dF_ST_dV, dF_H2_dV, dF_BZ_dV,
        dF_ETH_dV, dF_TOL_dV, dF_CH4_dV,
        dF_STEAM_dV, dT_dV
    ]


def run_case(T0, steam_ratio=14.5, V_final=10.0, npts=300):
    """
    Integrate the PFR model for a given inlet temperature and steam ratio.
    """
    F_STEAM0 = steam_ratio * F_EB0

    Y0 = [
        F_EB0,      # EB
        0.0,        # Styrene
        0.0,        # H2
        0.0,        # Benzene
        0.0,        # Ethylene
        0.0,        # Toluene
        0.0,        # Methane
        F_STEAM0,   # Steam
        T0          # Temperature
    ]

    V_span = (0.0, V_final)
    V_eval = np.linspace(0.0, V_final, npts)

    sol = solve_ivp(
        styrene_odes,
        V_span,
        Y0,
        method="BDF",
        t_eval=V_eval,
        atol=1e-10,
        rtol=1e-8
    )

    if not sol.success:
        raise RuntimeError(sol.message)

    return sol


# PART a-c

def solve_parts_abc():
    T_list = [800.0, 930.0, 1100.0]
    results = []

    for T0 in T_list:
        sol = run_case(T0, steam_ratio=14.5, V_final=V_FINAL)

        F_EB = sol.y[0, -1]
        F_ST = sol.y[1, -1]
        F_BZ = sol.y[3, -1]
        F_TOL = sol.y[5, -1]
        T_out = sol.y[8, -1]

        selectivity = F_ST / (F_BZ + F_TOL)
        conversion = (F_EB0 - F_EB) / F_EB0

        results.append({
            "T0 (K)": T0,
            "F_styrene_out (kmol/s)": F_ST,
            "F_benzene_out (kmol/s)": F_BZ,
            "F_toluene_out (kmol/s)": F_TOL,
            "Sbar_St/(B,T)": selectivity,
            "X_EB": conversion,
            "T_out (K)": T_out
        })

        # Plot flow profiles vs reactor volume
        plt.figure(figsize=(8, 5))
        plt.plot(sol.t, sol.y[1], label="Styrene")
        plt.plot(sol.t, sol.y[3], label="Benzene")
        plt.plot(sol.t, sol.y[5], label="Toluene")
        plt.xlabel("Reactor volume, V (m$^3$)")
        plt.ylabel("Molar flow rate (kmol/s)")
        plt.title(f"Species flow rates vs reactor volume, T0 = {int(T0)} K")
        plt.legend()
        plt.tight_layout()
        plt.show()

        # Plot temperature profile
        plt.figure(figsize=(8, 5))
        plt.plot(sol.t, sol.y[8])
        plt.xlabel("Reactor volume, V (m$^3$)")
        plt.ylabel("Temperature (K)")
        plt.title(f"Temperature vs reactor volume, T0 = {int(T0)} K")
        plt.tight_layout()
        plt.show()

    df = pd.DataFrame(results)
    print("\nParts (a)-(c) results:")
    print(df.to_string(index=False))

    return df


# PART d

def solve_part_d():

    T0_values = np.linspace(700.0, 1200.0, 101)
    Fsty_out = []

    for T0 in T0_values:
        sol = run_case(T0, steam_ratio=58.0, V_final=V_FINAL, npts=150)
        Fsty_out.append(sol.y[1, -1])

    Fsty_out = np.array(Fsty_out)
    idx = np.argmax(Fsty_out)

    T0_best = T0_values[idx]
    Fsty_best = Fsty_out[idx]

    plt.figure(figsize=(8, 5))
    plt.plot(T0_values, Fsty_out)
    plt.xlabel("Inlet temperature, T0 (K)")
    plt.ylabel("Outlet styrene flow rate (kmol/s)")
    plt.title("Part (d): Styrene outlet vs inlet temperature\nSteam/EB = 58")
    plt.tight_layout()
    plt.show()

    print(f"\nPart (d):")
    print(f"Best inlet temperature ≈ {T0_best:.1f} K")
    print(f"Maximum styrene outlet flow ≈ {Fsty_best:.6e} kmol/s")

    return T0_best, Fsty_best


# PART e

def solve_part_e():
    ratio_values = np.linspace(0.0, 100.0, 101)
    Fsty_out = []

    for ratio in ratio_values:
        sol = run_case(900.0, steam_ratio=ratio, V_final=V_FINAL, npts=150)
        Fsty_out.append(sol.y[1, -1])

    Fsty_out = np.array(Fsty_out)
    idx = np.argmax(Fsty_out)

    ratio_best = ratio_values[idx]
    Fsty_best = Fsty_out[idx]

    plt.figure(figsize=(8, 5))
    plt.plot(ratio_values, Fsty_out)
    plt.xlabel("Steam / ethylbenzene molar ratio")
    plt.ylabel("Outlet styrene flow rate (kmol/s)")
    plt.title("Part (e): Styrene outlet vs steam/EB ratio at 900 K")
    plt.tight_layout()
    plt.show()

    print(f"\nPart (e):")
    print(f"Best steam/EB ratio ≈ {ratio_best:.1f}")
    print(f"Maximum styrene outlet flow ≈ {Fsty_best:.6e} kmol/s")

    return ratio_best, Fsty_best

df_abc = solve_parts_abc()
T0_best, Fsty_best_d = solve_part_d()
ratio_best, Fsty_best_e = solve_part_e()