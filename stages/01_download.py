import requests
import os

url = "https://zenodo.org/api/records/15094979/files/BigSolDBv2.0.csv/content"
output_path = "download/BigSolDBv2.0.csv"

os.makedirs("download", exist_ok=True)

print(f"Downloading {url} to {output_path}...")
response = requests.get(url, stream=True)
response.raise_for_status()

with open(output_path, "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)

print("Download complete.")
