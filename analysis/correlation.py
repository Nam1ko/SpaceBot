import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_PATH / "data" / "cleaned_exoplanets.csv"

df = pd.read_csv(DATA_PATH)

numeric_data = df.select_dtypes(include="number")

correlation = numeric_data.corr(method="pearson")

fig, ax = plt.subplots(figsize=(10, 8))

image = ax.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)

ax.set_xticks(range(len(correlation.columns)))
ax.set_yticks(range(len(correlation.columns)))

ax.set_xticklabels(correlation.columns, rotation=45, ha="right")
ax.set_yticklabels(correlation.columns)

for i in range(len(correlation.columns)):
    for j in range(len(correlation.columns)):
        value = correlation.iloc[i, j]
        ax.text(j, i, f"{value:.2f}", ha="center", va="center")

plt.colorbar(image, ax=ax, label="Коэффициент корреляции")
plt.title("Корреляционная матрица характеристик экзопланет")
plt.tight_layout()

OUTPUT_PATH = BASE_PATH / "reports" / "figures" / "correlation_matrix.png"

plt.savefig(OUTPUT_PATH, dpi=300)
plt.show()