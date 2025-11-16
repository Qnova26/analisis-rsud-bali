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

df['HARI'] = pd.to_datetime(df['Tanggal'], errors='coerce').dt.day_name(locale='id_ID')
urutan_hari = ['Senin','Selasa','Rabu','Kamis','Jumat']
hari_counts = df['HARI'].value_counts().reindex(urutan_hari)

plt.figure(figsize=(8,5))
sns.barplot(x=hari_counts.index, y=hari_counts.values, palette='Set3')
plt.title("Jumlah Operasi per Hari")
plt.xlabel("Hari")
plt.ylabel("Jumlah Tindakan")

# Tandai hari terbanyak
max_hari = hari_counts.idxmax()
plt.axvline(hari_counts.index.get_loc(max_hari), color='red', linestyle='--', label=f'Terpadat: {max_hari}')
plt.legend()
plt.tight_layout()
plt.show()
