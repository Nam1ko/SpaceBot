from pathlib import Path
import pandas as pd

base_path = Path(__file__).resolve().parent.parent
file_path = base_path / "data" / "exoplanets.csv"
output_path = base_path / "data" / "cleaned_exoplanets.csv"

data = pd.read_csv(file_path)

columns = [
    "pl_name",
    "disc_year",
    "discoverymethod",
    "pl_masse",
    "pl_rade",
    "pl_orbper",
    "pl_eqt",
    "sy_dist"
]

data = data[columns]

data = data.drop_duplicates(subset=["pl_name"])
data = data.dropna(subset=["pl_name", "disc_year", "discoverymethod"])

data.to_csv(output_path, index=False)

print("Подготовка данных завершена")
print("Количество записей:", len(data))
print("Количество столбцов:", len(data.columns))
print("Файл сохранён:", output_path)