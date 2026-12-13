from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

base_path = Path(__file__).resolve().parent.parent
file_path = base_path / "data" / "cleaned_exoplanets.csv"
output_path = base_path / "reports" / "figures"

output_path.mkdir(parents=True, exist_ok=True)

data = pd.read_csv(file_path)

year_counts = data["disc_year"].value_counts().sort_index()

plt.figure(figsize=(12, 6))
year_counts.plot(kind="bar")
plt.title("Number of Exoplanet Discoveries by Year")
plt.xlabel("Year")
plt.ylabel("Number of Discoveries")
plt.tight_layout()
plt.savefig(output_path / "discoveries_by_year.png")
plt.close()

method_counts = data["discoverymethod"].value_counts()

plt.figure(figsize=(10, 7))
method_counts.plot(kind="bar")
plt.title("Exoplanet Discovery Methods")
plt.xlabel("Discovery Method")
plt.ylabel("Number of Planets")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(output_path / "discovery_methods.png")
plt.close()

plt.figure(figsize=(10, 6))
mass_data = data["pl_masse"].dropna()
plt.hist(mass_data, bins=30, log=True)
plt.title("Distribution of Exoplanet Masses")
plt.xlabel("Mass (Earth masses)")
plt.ylabel("Frequency (log scale)")
plt.tight_layout()
plt.savefig(output_path / "planet_masses.png")
plt.close()

plt.figure(figsize=(10, 6))
radius_data = data["pl_rade"].dropna()
plt.hist(radius_data, bins=30, log=True)
plt.title("Distribution of Exoplanet Radii")
plt.xlabel("Radius (Earth radii)")
plt.ylabel("Frequency (log scale)")
plt.tight_layout()
plt.savefig(output_path / "planet_radii.png")
plt.close()