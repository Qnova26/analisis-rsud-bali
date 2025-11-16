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

# Filter pasien anak (<18 tahun)
anak = data[data['Usia'] < 18].copy()

# Ringkas tindakan
def ringkas_tindakan(tindakan):
    tindakan = tindakan.upper()
    if 'CDL' in tindakan or 'CVC' in tindakan:
        return 'CDL/CVC'
    if 'AVF' in tindakan or 'SHUNT' in tindakan:
        return 'AVF/AV Shunt'
    if 'SKLEROTERAPI' in tindakan:
        return 'Skleroterapi'
    if 'HEMANGIOMA' in tindakan or 'AVM' in tindakan or 'EMBOLISASI' in tindakan:
        return 'Embolisasi/Angiografi'
    return 'Lainnya'

anak['Tindakan_Ringkas'] = anak['Tindakan'].apply(ringkas_tindakan)
anak_tindakan_counts = anak['Tindakan_Ringkas'].value_counts().head(5)

# Ringkas diagnosa anak
def ringkas_diag(diag):
    diag = diag.upper()
    if 'CKD' in diag or 'HEMODIALYSIS' in diag or 'HD' in diag:
        return 'CKD/HD'
    if 'AKI' in diag:
        return 'AKI'
    if 'LUPUS' in diag or 'SLE' in diag:
        return 'Lupus Nefritis'
    if 'AVM' in diag:
        return 'AVM'
    if 'HEMANGIOMA' in diag:
        return 'Hemangioma'
    return 'Lainnya'

anak['Diagnosa_Ringkas'] = anak['Diagnosa'].apply(ringkas_diag)
anak_diag_counts = anak['Diagnosa_Ringkas'].value_counts().head(5)

# Plot dua grafik horizontal berdampingan
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Grafik tindakan
sns.barplot(
    x=anak_tindakan_counts.values.astype(int), 
    y=anak_tindakan_counts.index, 
    palette="Greens",
    ax=axes[0]
)
axes[0].set_title("Tindakan Terbanyak pada Anak")
axes[0].set_xlabel("Jumlah Tindakan")
axes[0].set_ylabel("Jenis Tindakan")
axes[0].xaxis.set_major_locator(plt.MaxNLocator(integer=True))
for i, v in enumerate(anak_tindakan_counts.values):
    axes[0].text(int(v) + 0.1, i, str(int(v)), color='black', va='center', fontsize=10)

# Grafik diagnosa
sns.barplot(
    x=anak_diag_counts.values.astype(int), 
    y=anak_diag_counts.index, 
    palette="Greens",
    ax=axes[1]
)
axes[1].set_title("Diagnosa Terbanyak pada Anak")
axes[1].set_xlabel("Jumlah Kasus")
axes[1].set_ylabel("Diagnosa")
axes[1].xaxis.set_major_locator(plt.MaxNLocator(integer=True))
for i, v in enumerate(anak_diag_counts.values):
    axes[1].text(int(v) + 0.1, i, str(int(v)), color='black', va='center', fontsize=10)

plt.suptitle("Tindakan & Diagnosa Terbanyak pada Pasien Anak (<18 Tahun)", fontsize=14, fontweight='bold')
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()
