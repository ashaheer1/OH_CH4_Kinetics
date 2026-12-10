import numpy as np
import pandas as pd
import csv

# Conversion factor
E_to_kcal = 627.509474 

Inp = pd.read_csv("../data/species_summary.csv")
Out = "../data/mess_energies.csv"


data = Inp[['Species','DLPNO_Energy_Eh','DFT_ZPE_Eh']].copy()

data['Energy_Eh'] = data['DLPNO_Energy_Eh'] + data['DFT_ZPE_Eh']
data['Energy_kcal_mol'] = data['Energy_Eh'] * E_to_kcal

#Reference Energy of OH + CH4
Energy_ref = data.loc[data['Species'].isin(['OH','CH4']), 'Energy_kcal_mol'].sum()

#Reference Energy of H2O + CH3
E_prod = data.loc[data['Species'].isin(['H2O','CH3']), 'Energy_kcal_mol'].sum()

#Energy for TS and W1
data['Relative_E_kcal_mol'] = data['Energy_kcal_mol'] - Energy_ref

data.loc[data['Species'].isin(['OH', 'CH4']), 'Relative_E_kcal_mol'] = 0.0
data.loc[data['Species'].isin(['H2O', 'CH3']), 'Relative_E_kcal_mol'] = E_prod - Energy_ref


rel = data.set_index('Species')['Relative_E_kcal_mol']

wd1 = rel['TS'] - rel['W1']     # TS relative to the well side
wd2 = rel['TS'] - rel['H2O']    # TS relative to the product side (H2O row holds E_prod - E_ref)

print(f"Eckart WellDepth 1 (TS - W1): {wd1:.6f}")
print(f"Eckart WellDepth 2 (TS - P) : {wd2:.6f}")
print(f"Difference (should equal W1 -> P reaction energy): {wd2 - wd1:.6f}  vs  {rel['W1'] - rel['H2O']:.6f}")

data.to_csv(Out, index=False)

print(data)
