import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import re

# Daftar file
file_list = [
    "IKI Vaskuler Januari 2025.xlsx",
    "IKI Vaskuler Februari 2025.xlsx",
    "IKI Vaskuler Maret 2025.xlsx",
    "IKI Vaskuler April 2025.xlsx",
    "IKI Vaskuler MEI 2025.xlsx"
]

# Gabungkan data Diagnosa dari sheet Laporan OK IBS
all_data = []
for file in file_list:
    if os.path.exists(file):
        df = pd.read_excel(file, sheet_name="Laporan OK IBS", skiprows=1)
        if 'Diagnosa' in df.columns:
            all_data.append(df[['Diagnosa']])
data = pd.concat(all_data, ignore_index=True)
data = data.dropna(subset=['Diagnosa'])
data['Diagnosa'] = data['Diagnosa'].str.upper()

# Fungsi ringkas diagnosa (maksimal 2-3 kata, seragam)
def ringkas_diag(text):
    if "CKD" in text and ("HD" in text or "HEMODIALYSIS" in text):
        return "CKD V + HD"
    if "CKD" in text:
        return "CKD V"
    if "MALFUNGSI AVF" in text or "MALFUNGSI AV SHUNT" in text:
        return "MALFUNGSI AVF"
    if "FAILED AVF" in text:
        return "FAILED AVF"
    if "CVI" in text:
        return "CVI"
    if "PAD" in text:
        return "PAD"
    if "CLTI" in text:
        return "CLTI"
    if "FASCIITIS" in text or "FASCITIS" in text:
        return "FASCIITIS"
    if "CELLULITIS" in text or "SELULITIS" in text:
        return "SELULITIS"
    if "SEPSIS" in text:
        return "SEPSIS"
    if "ULKUS" in text:
        return "ULKUS"
    if "PSEUDOANEURISMA" in text:
        return "PSEUDOANEURISMA"
    if "AVM" in text:
        return "AVM"
    if "CHEMOPORT" in text:
        return "CHEMOPORT"
    if "HEMANGIOMA" in text:
        return "HEMANGIOMA"
    if "CLI" in text:
        return "CLI"
    if "DMDF" in text and "WAGNER" in text:
        # Gabungkan semua grade Wagner jadi satu
        return "DMDF WAGNER"
    return text.split("\n")[0][:20].strip() + ("..." if len(text.split("\n")[0]) > 20 else "")

data['Diagnosa_Singkat'] = data['Diagnosa'].apply(ringkas_diag)

# Hitung 10 besar diagnosa singkat
top_diag = data['Diagnosa_Singkat'].value_counts().head(10).sort_values(ascending=True)
top_diag_df = top_diag.reset_index()
top_diag_df.columns = ['Diagnosa', 'Jumlah']

plt.figure(figsize=(9,6))
ax = sns.barplot(
    x='Jumlah', 
    y='Diagnosa', 
    data=top_diag_df,
    palette=sns.color_palette("Greens", len(top_diag_df))
)
plt.title("10 Diagnosa Kasus Vaskuler Terbanyak pada Tindakan Operasi (OK IBS)", fontsize=15, fontweight='bold')
plt.xlabel("Jumlah Kasus", fontsize=12)
plt.ylabel("Diagnosa", fontsize=12)

# Tambahkan label jumlah di ujung batang
for i, v in enumerate(top_diag_df['Jumlah']):
    ax.text(v + 0.5, i, str(v), color='black', va='center', fontsize=11, fontweight='bold')

plt.subplots_adjust(left=0.32, right=0.98)
plt.tight_layout()
plt.show()
