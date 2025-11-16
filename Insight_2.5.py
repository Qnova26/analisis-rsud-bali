import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings

warnings.filterwarnings("ignore")

# Daftar file, sesuaikan jika nama file berbeda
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

# Gabung data dari semua file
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
data['Bulan'] = data['Tanggal'].dt.to_period('M')
data['JK'] = data['JK'].astype(str).str.strip().str.upper()
data['Usia'] = data['Umur'].apply(extract_age)
data = data.dropna(subset=['JK', 'DPJP', 'Tindakan'])

top_tindakan = data['Tindakan'].value_counts().head(5)

plt.figure(figsize=(8,5))
top_tindakan = data['Tindakan'].value_counts().head(5).sort_values()
sns.barplot(x=top_tindakan.values, y=top_tindakan.index, color='#388e3c')
plt.title("5 Tindakan Bedah Vaskuler Terbanyak", fontsize=14, fontweight='bold')
plt.xlabel("Jumlah Tindakan", fontsize=12)
plt.ylabel("Jenis Tindakan", fontsize=12)
plt.tight_layout()
plt.show()