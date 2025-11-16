import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings

warnings.filterwarnings("ignore")

file_list = [
    "IKI Vaskuler Januari 2025.xlsx",
    "IKI Vaskuler Februari 2025.xlsx",
    "IKI Vaskuler Maret 2025.xlsx",
    "IKI Vaskuler April 2025.xlsx",
    "IKI Vaskuler MEI 2025.xlsx"
]

def extract_age(umur):
    if pd.isnull(umur): return None
    umur = str(umur)
    for s in ['thn', 'th', 'Tthn', 'thn,']:
        umur = umur.replace(s, '')
    try:
        return int(umur.strip())
    except:
        return None

all_data = []
for file in file_list:
    if os.path.exists(file):
        df = pd.read_excel(file, sheet_name='Laporan OK IBS', skiprows=1)
        df = df.rename(columns={
            'Tanggal': 'Tanggal',
            'JK': 'JK',
            'Umur': 'Umur',
            'DPJP': 'DPJP',
            'Tindakan': 'Tindakan'
        })
        all_data.append(df)
    else:
        print(f"File tidak ditemukan: {file}")

data = pd.concat(all_data, ignore_index=True)
data['Tanggal'] = pd.to_datetime(data['Tanggal'], errors='coerce')
data['JK'] = data['JK'].astype(str).str.strip().str.upper()
data['Usia'] = data['Umur'].apply(extract_age)
data = data.dropna(subset=['JK', 'DPJP', 'Tindakan', 'Usia'])

# Kelompokkan usia ke dalam interval medis umum
bins = [0, 18, 30, 45, 60, 75, 120]
labels = ['<18', '18-29', '30-44', '45-59', '60-74', '≥75']
data['Kelompok Usia'] = pd.cut(data['Usia'], bins=bins, labels=labels, right=False)

usia_counts = data['Kelompok Usia'].value_counts().sort_index()

plt.figure(figsize=(8,5))
sns.barplot(x=usia_counts.index, y=usia_counts.values, color='#388e3c')
plt.title("Distribusi Kelompok Usia Pasien Operasi Vaskuler", fontsize=14, fontweight='bold')
plt.xlabel("Kelompok Usia (tahun)", fontsize=12)
plt.ylabel("Jumlah Pasien", fontsize=12)
plt.tight_layout()
plt.show()
