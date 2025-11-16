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

# Membuat kolom 'HARI' dari kolom 'Tanggal'
df['HARI'] = pd.to_datetime(df['Tanggal'], errors='coerce').dt.day_name(locale='id_ID')

# Urutan hari dalam bahasa Indonesia
urutan_hari = ['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu']

# Hitung jumlah tindakan per hari (hanya hari Senin-Jumat jika ingin sesuai kode awal)
hari_counts = df['HARI'].value_counts().reindex(urutan_hari[:5])

plt.figure(figsize=(8,5))
sns.barplot(x=hari_counts.index, y=hari_counts.values, palette='Set2')
plt.title("Distribusi Operasi per Hari")
plt.xlabel("Hari")
plt.ylabel("Jumlah Tindakan")
plt.tight_layout()
plt.show()
