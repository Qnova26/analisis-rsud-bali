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

# Hitung jumlah tindakan per pasien berdasarkan No RM
jumlah_tindakan = df['No RM'].value_counts()
tindakan_kategori = jumlah_tindakan.apply(lambda x: '1 Tindakan' if x == 1 else 'Lebih dari 1')

plt.figure(figsize=(6,6))
tindakan_kategori.value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Distribusi Jumlah Tindakan per Pasien")
plt.ylabel('')
plt.tight_layout()
plt.show()
