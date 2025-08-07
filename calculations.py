def reluctance (length, mu, area):
    return length/(mu*area)

A_cross_section = 0.0004 # m^2
N = 250 # Number of turns
I = 2 # Amps
NI = N*I # Voltage equivalent for magnetic circuits
R_y1 = reluctance(0.03, 0.00035, A_cross_section) # units are m, H/m, m^2
R_y2 = reluctance(0.1, 0.00035, A_cross_section) # units are m, H/m, m^2
R_g = reluctance(0.1, 0.00000125663753, A_cross_section) # units are m, H/m, m^2
R_pm = reluctance(0.0127, 0.00000125663753, A_cross_section) # units are m, H/m, m^2
flux_pm = 0.5*A_cross_section # Wb


flux2_num = 4*NI-(R_g+2*R_y2)*(2*NI+R_pm*flux_pm)/(R_g+2*R_y2-2*R_y1+R_pm)
flux2_den = R_g+2*R_y2 - ((2*R_y1-R_pm)*(R_g+2*R_y2)) / (R_g+2*R_y2-2*R_y1+R_pm) 
flux2 = flux2_num/flux2_den

flux1_num = 2*NI-flux2*(2*R_y1-R_pm) + R_pm*flux_pm
flux1_den = R_g+2*R_y2-2*R_y1+R_pm
flux1 = flux1_num/flux1_den

print("B field for 1 is " + str(flux1/A_cross_section) + " T")
print("B field for 2 is " + str(flux2/A_cross_section) + " T")
