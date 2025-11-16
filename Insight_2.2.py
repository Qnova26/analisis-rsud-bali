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

# Plot dengan warna gradasi hijau
plt.figure(figsize=(5,4))

# Buat objek ax agar bisa diberi anotasi
ax = sns.countplot(
    x='JK',
    data=data,
    order=['L','P'],
    palette=sns.color_palette("Greens", 2)
)

plt.title('Proporsi Pasien Laki-laki vs Perempuan', fontsize=13, fontweight='bold')
plt.xlabel('Jenis Kelamin', fontsize=11)
plt.ylabel('Jumlah Pasien', fontsize=11)

# Tambahkan label jumlah di atas batang
for p in ax.patches:
    ax.annotate(
        f'{int(p.get_height())}', 
        (p.get_x() + p.get_width() / 2., p.get_height()),
        ha='center', va='bottom', fontsize=11, color='black'
    )

plt.tight_layout()
plt.show()
