import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Daftar file bulanan
file_list = [
    "IKI Vaskuler Januari 2025.xlsx",
    "IKI Vaskuler Februari 2025.xlsx",
    "IKI Vaskuler Maret 2025.xlsx",
    "IKI Vaskuler April 2025.xlsx",
    "IKI Vaskuler MEI 2025.xlsx"
]

# Gabungkan data Tindakan dari sheet Laporan OK IBS
all_data = []
for file in file_list:
    if os.path.exists(file):
        df = pd.read_excel(file, sheet_name="Laporan OK IBS", skiprows=1)
        if 'Tindakan' in df.columns:
            all_data.append(df[['Tindakan']])
data = pd.concat(all_data, ignore_index=True)
data = data.dropna(subset=['Tindakan'])
data['Tindakan'] = data['Tindakan'].str.strip().str.upper()

# Ambil 7 tindakan paling sering (AVF tetap dipisah)
top_tindakan = data['Tindakan'].value_counts().head(7).sort_values(ascending=True)
top_tindakan_df = top_tindakan.reset_index()
top_tindakan_df.columns = ['Tindakan', 'Jumlah']

plt.figure(figsize=(9, 5))
ax = sns.barplot(
    x='Jumlah',
    y='Tindakan',
    data=top_tindakan_df,
    palette=sns.color_palette("Greens", len(top_tindakan_df))
)
plt.title("7 Tindakan Operasi Vaskuler Terbanyak", fontsize=14, fontweight='bold')
plt.xlabel("Jumlah Tindakan", fontsize=11)
plt.ylabel("Jenis Tindakan", fontsize=11)
ax.tick_params(axis='y', labelsize=11)

# Tambahkan label jumlah di ujung batang
for i, v in enumerate(top_tindakan_df['Jumlah']):
    ax.text(v + 0.2, i, str(v), color='black', va='center', fontsize=10)

plt.subplots_adjust(left=0.32, right=0.98, top=0.9, bottom=0.15)
plt.show()
