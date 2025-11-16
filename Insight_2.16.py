import pandas as pd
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

# Filter data pasien dengan diagnosa mengandung 'DM'
dm_df = df[df['Diagnosa'].str.contains("DM", case=False, na=False)]
sub_diagnosa_counts = dm_df['Diagnosa'].value_counts()

# Ambil 10 besar, sisanya digabung jadi 'Lainnya'
top_n = 10
top_counts = sub_diagnosa_counts.head(top_n)
if len(sub_diagnosa_counts) > top_n:
    lainnya = sub_diagnosa_counts[top_n:].sum()
    top_counts['Lainnya'] = lainnya

# Buat singkatan DM1, DM2, ...
singkatan = [f"DM{i+1}" for i in range(len(top_counts)-1)] + (["Lainnya"] if len(top_counts) > top_n else [])
plt.figure(figsize=(10,6))
plt.barh(singkatan, top_counts.values, color='tomato')
plt.title("10 Diagnosa Lanjutan Pasien DM Terbanyak")
plt.xlabel("Jumlah")
plt.ylabel("Singkatan Diagnosa")

# Tambahkan label jumlah pada bar
for i, v in enumerate(top_counts.values):
    plt.text(v + 0.05, i, str(v), va='center')

plt.tight_layout()
plt.show()
