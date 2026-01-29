import pandas as pd
import os

input_path = "download/BigSolDBv2.0.csv"
output_path = "brick/data.parquet"

os.makedirs("brick", exist_ok=True)

print(f"Reading {input_path}...")
df = pd.read_csv(input_path)

# Rename columns to snake_case and standard names
rename_map = {
    "SMILES_Solute": "smiles",
    "Temperature_K": "temperature_k",
    "Solvent": "solvent_name",
    "SMILES_Solvent": "solvent_smiles",
    "Solubility(mole_fraction)": "solubility_mole_fraction",
    "Solubility(mol/L)": "solubility_molar",
    "LogS(mol/L)": "log_s",
    "Compound_Name": "compound_name",
    "CAS": "cas_number",
    "PubChem_CID": "pubchem_cid",
    "FDA_Approved": "fda_approved",
    "Source": "source_reference"
}

df = df.rename(columns=rename_map)

# Ensure data types
df["pubchem_cid"] = df["pubchem_cid"].astype("Int64") # Handle NaNs if any, though likely not for integer IDs

print(f"Writing parquet to {output_path}...")
df.to_parquet(output_path, index=False)
print("Build complete.")
