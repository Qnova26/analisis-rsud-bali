import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import calendar

# Daftar file, tambahkan jika ada file lain
file_list = [
    "IKI Vaskuler Januari 2025.xlsx",
    "IKI Vaskuler Februari 2025.xlsx",
    "IKI Vaskuler Maret 2025.xlsx",
    "IKI Vaskuler April 2025.xlsx",
    "IKI Vaskuler MEI 2025.xlsx"
]

all_data = []
for file in file_list:
    if os.path.exists(file):
        df = pd.read_excel(file, sheet_name='Laporan OK IBS', skiprows=1)
        df = df.rename(columns={
            'Tanggal': 'Tanggal'
        })
        all_data.append(df)
    else:
        print(f"File tidak ditemukan: {file}")

data = pd.concat(all_data, ignore_index=True)
data['Tanggal'] = pd.to_datetime(data['Tanggal'], errors='coerce')
data = data.dropna(subset=['Tanggal'])
data['Bulan'] = data['Tanggal'].dt.month

# Hitung jumlah tindakan per bulan (semua tahun)
tindakan_per_bulan = data.groupby('Bulan').size().reindex(range(1,6), fill_value=0)
bulan_labels = [calendar.month_name[i] for i in range(1,6)]

plt.figure(figsize=(10,5))
sns.barplot(x=bulan_labels, y=tindakan_per_bulan.values, color='#388e3c')
plt.title("Jumlah Tindakan Operasi Vaskuler per Bulan", fontsize=14, fontweight='bold')
plt.xlabel("Bulan", fontsize=12)
plt.ylabel("Jumlah Tindakan", fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()