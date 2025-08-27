import sympy as sp
from sympy import symbols, Eq, solve
import math
import numpy as np

def reluctance (length, mu, mu_air, area):
    return length/(mu*mu_air*area)
    
A_cross_section = 0.00011 # m^2
A_pm = 0.0002 # m^2
N = 50 # Number of turns
I = 0.8 # Amps
NI = N*I # Voltage equivalent for magnetic circuits
L_y1 = 0.0385
L_y2 = 0.0272
L_y3 = 0.0385
L_gap = 0.002
mu_steel = 442097.70641 # from looking at BH graph and finding the slope
mu_pm = 1.05
mu_air = 4*math.pi*10**-7

R_y1 = reluctance(L_y1, mu_steel, mu_air, A_cross_section) # units are m, H/m, m^2
R_y2 = reluctance(L_y2+L_y3, mu_steel, mu_air, A_cross_section) # units are m, H/m, m^2
R_g = reluctance(L_gap, 1, mu_air, A_cross_section) # units are m, H/m, m^2
R_pm = reluctance(L_gap, mu_pm, mu_air, A_pm) # units are m, H/m, m^2
flux_pm = 0.2*A_pm # Wb = T*m^2

f1, f2, f3, f_pm = symbols('f1 f2 f3 f_pm')
eq1 = Eq((R_g+2*R_y2)*f1+2*R_y1*f3+R_pm*f_pm, 2*NI)
eq2 = Eq(-(R_g+2*R_y2)*f2+2*R_y1*f3+R_pm*f_pm, 0)
eq3 = Eq(f3-f_pm, flux_pm)
eq4 = Eq(f1-f2-f3, 0)

output = solve([eq1,eq2, eq3, eq4],f1,f2, f3, f_pm,dict=True)
print(output)
print("B field at 1 is " + str(output[0][f1]/A_cross_section*1000) + " mT")
print("B field at 2 is " + str(output[0][f2]/A_cross_section*1000) + " mT")
