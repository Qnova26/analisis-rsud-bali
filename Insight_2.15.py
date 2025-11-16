import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

files = [
    "IKI Vaskuler Januari 2025.xlsx",
    "IKI Vaskuler Februari 2025.xlsx",
    "IKI Vaskuler Maret 2025.xlsx",
    "IKI Vaskuler April 2025.xlsx",
    "IKI Vaskuler MEI 2025.xlsx"
]
df_list = [pd.read_excel(f, skiprows=1) for f in files]
df = pd.concat(df_list, ignore_index=True)

# Hitung 10 diagnosa terbanyak
diagnosa_counts = df['Diagnosa'].value_counts().head(10)

# Buat singkatan D1, D2, ...
singkatan = [f"D{i+1}" for i in range(len(diagnosa_counts))]
map_singkat = dict(zip(diagnosa_counts.index, singkatan))

plt.figure(figsize=(10,6))
sns.barplot(x=diagnosa_counts.values, y=singkatan, palette='flare')
plt.title("10 Diagnosa Terbanyak Pasien Vaskuler")
plt.xlabel("Jumlah")
plt.ylabel("Singkatan Diagnosa")
plt.tight_layout()
plt.show()
