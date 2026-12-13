from pathlib import Path
from scipy.stats import pearsonr
import pandas as pd

base_path = Path(__file__).resolve().parent.parent
file_path = base_path / "data" / "cleaned_exoplanets.csv"

data = pd.read_csv(file_path)

print("ОБЩАЯ ИНФОРМАЦИЯ")
print("Количество экзопланет:", len(data))
print("Годы открытия:", data["disc_year"].min(), "-", data["disc_year"].max())

print("\nСПОСОБЫ ОБНАРУЖЕНИЯ")
print(data["discoverymethod"].value_counts())

print("\nСТАТИСТИКА МАССЫ")
print(data["pl_masse"].describe())

print("\nСТАТИСТИКА РАДИУСА")
print(data["pl_rade"].describe())

print("\nСТАТИСТИКА ОРБИТАЛЬНОГО ПЕРИОДА")
print(data["pl_orbper"].describe())

print("\nКОЛИЧЕСТВО ОТКРЫТИЙ ПО ГОДАМ")
print(data["disc_year"].value_counts().sort_index())

print("\nПРОВЕРКА СТАТИСТИЧЕСКОЙ ГИПОТЕЗЫ")

correlation_data = data[["pl_masse", "pl_rade"]].dropna()

correlation, p_value = pearsonr(
    correlation_data["pl_masse"],
    correlation_data["pl_rade"]
)

print("Количество планет:", len(correlation_data))
print("Коэффициент корреляции:", round(correlation, 4))
print("P-value:", p_value)

if p_value < 0.05:
    print("Нулевая гипотеза отвергается.")
    print("Корреляция статистически значима.")
else:
    print("Нет оснований отвергнуть нулевую гипотезу.")