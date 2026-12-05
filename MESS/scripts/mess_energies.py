import numpy as np
import pandas as pd
import csv

# Conversion factor
E_to_kcal = 627.509474 

Inp = pd.read_csv("../../Molecular_Properties/species_summary.csv")
Out = "../../Molecular_Properties/mess_energies.csv"


data = Inp[['Species','DLPNO_Energy_Eh','DFT_ZPE_Eh']].copy()

data['Energy_Eh'] = (data['DLPNO_Energy_Eh'] + data['DFT_ZPE_Eh'])

data['Energy_kcal_mol'] = data['Energy_Eh'] * E_to_kcal

data.to_csv(Out, index='False')

print(data)
