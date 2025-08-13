import math

def reluctance (length, mu, mu_air, area):
    return length/(mu*mu_air*area)

A_cross_section = 0.00011 # m^2
N = 250 # Number of turns
I = 0.5 # Amps
NI = N*I # Voltage equivalent for magnetic circuits
L_y1 = 0.0385
L_y2 = 0.0272
L_y3 = 0.0385
L_gap = 0.002
mu_steel = 44209.70641 # from looking at BH graph and finding the slope
mu_pm = 1.05
mu_air = 4*math.pi*10**-7
R_y1 = reluctance(L_y1, mu_steel, mu_air, A_cross_section) # units are m, H/m, m^2
R_y2 = reluctance(L_y2+L_y3, mu_steel, mu_air, A_cross_section) # units are m, H/m, m^2
R_g = reluctance(L_gap, 1, mu_air, A_cross_section) # units are m, H/m, m^2
R_pm = reluctance(L_gap, mu_pm, mu_air, A_cross_section) # units are m, H/m, m^2
flux_pm = 0.5*A_cross_section # Wb

flux2_num = 4*NI-(R_g+2*R_y2)*(2*NI+R_pm*flux_pm)/(R_g+2*R_y2-2*R_y1+R_pm)
flux2_den = R_g+2*R_y2 - ((2*R_y1-R_pm)*(R_g+2*R_y2)) / (R_g+2*R_y2-2*R_y1+R_pm) 
flux2 = flux2_num/flux2_den

flux1_num = 2*NI-flux2*(2*R_y1-R_pm) + R_pm*flux_pm
flux1_den = R_g+2*R_y2-2*R_y1+R_pm
flux1 = flux1_num/flux1_den

print("B field for 1 is " + str(flux1/A_cross_section) + " T")
print("B field for 2 is " + str(flux2/A_cross_section) + " T")
