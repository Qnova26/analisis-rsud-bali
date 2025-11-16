import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import re

# Daftar file bulanan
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
    m = re.search(r'\d+', umur)
    if m: return int(m.group())
    return None

# Gabungkan data dari sheet Laporan OK IBS
all_data = []
for file in file_list:
    if os.path.exists(file):
        df = pd.read_excel(file, sheet_name="Laporan OK IBS", skiprows=1)
        if {'Umur','Tindakan','Diagnosa'}.issubset(df.columns):
            all_data.append(df[['Umur','Tindakan','Diagnosa']])
data = pd.concat(all_data, ignore_index=True)
data['Usia'] = data['Umur'].apply(extract_age)
data = data.dropna(subset=['Usia','Tindakan','Diagnosa'])

# Filter dewasa (40-59) dan lansia (>=60)
dewasa_lansia = data[data['Usia'] >= 40].copy()

# Ringkas tindakan
def ringkas_tindakan(tindakan):
    tindakan = tindakan.upper()
    if 'AVF' in tindakan or 'SHUNT' in tindakan:
        return 'AVF/AV Shunt'
    if 'CDL' in tindakan or 'CVC' in tindakan:
        return 'CDL/CVC'
    if 'STRIP' in tindakan or 'PHLEB' in tindakan:
        return 'Stripping/Phlebectomy'
    if 'AMPUTASI' in tindakan:
        return 'Amputasi'
    if 'DEBRID' in tindakan:
        return 'Debridement'
    return 'Lainnya'

dewasa_lansia['Tindakan_Ringkas'] = dewasa_lansia['Tindakan'].apply(ringkas_tindakan)
tindakan_counts = dewasa_lansia['Tindakan_Ringkas'].value_counts().head(6)

# Ringkas diagnosa
def ringkas_diag(diag):
    diag = diag.upper()
    if 'CKD' in diag or 'HEMODIALYSIS' in diag or 'HD' in diag:
        return 'CKD/HD'
    if 'DMDF' in diag or 'WAGNER' in diag:
        return 'DMDF/DFS'
    if 'CVI' in diag:
        return 'CVI'
    if 'PAD' in diag:
        return 'PAD'
    if 'CLTI' in diag:
        return 'CLTI'
    if 'FASCIITIS' in diag or 'FASCITIS' in diag:
        return 'Fasciitis'
    if 'SEPSIS' in diag:
        return 'Sepsis'
    return 'Lainnya'

dewasa_lansia['Diagnosa_Ringkas'] = dewasa_lansia['Diagnosa'].apply(ringkas_diag)
diag_counts = dewasa_lansia['Diagnosa_Ringkas'].value_counts().head(6)

# Plot dua grafik horizontal berdampingan
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Grafik tindakan
sns.barplot(
    x=tindakan_counts.values.astype(int), 
    y=tindakan_counts.index, 
    palette="Greens",
    ax=axes[0]
)
axes[0].set_title("Tindakan Terbanyak Dewasa & Lansia")
axes[0].set_xlabel("Jumlah Tindakan")
axes[0].set_ylabel("Jenis Tindakan")
for i, v in enumerate(tindakan_counts.values):
    axes[0].text(int(v) + 0.1, i, str(int(v)), color='black', va='center', fontsize=10)

# Grafik diagnosa
sns.barplot(
    x=diag_counts.values.astype(int), 
    y=diag_counts.index, 
    palette="Greens",
    ax=axes[1]
)
axes[1].set_title("Diagnosa Terbanyak Dewasa & Lansia")
axes[1].set_xlabel("Jumlah Kasus")
axes[1].set_ylabel("Diagnosa")
for i, v in enumerate(diag_counts.values):
    axes[1].text(int(v) + 0.1, i, str(int(v)), color='black', va='center', fontsize=10)

plt.suptitle("Tindakan & Diagnosa Terbanyak pada Pasien Dewasa dan Lansia (≥40 Tahun)", fontsize=14, fontweight='bold')
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()
