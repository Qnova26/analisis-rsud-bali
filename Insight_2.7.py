import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from collections import Counter
import itertools
import re

# Daftar file bulanan
file_list = [
    "IKI Vaskuler Januari 2025.xlsx",
    "IKI Vaskuler Februari 2025.xlsx",
    "IKI Vaskuler Maret 2025.xlsx",
    "IKI Vaskuler April 2025.xlsx",
    "IKI Vaskuler MEI 2025.xlsx"
]

# Gabungkan data Residen dari sheet Laporan OK IBS
all_data = []
for file in file_list:
    if os.path.exists(file):
        df = pd.read_excel(file, sheet_name="Laporan OK IBS", skiprows=1)
        if 'Residen' in df.columns:
            all_data.append(df[['Residen']])
data = pd.concat(all_data, ignore_index=True)
data = data.dropna(subset=['Residen'])

# Fungsi untuk singkat nama residen (ambil inisial dalam kurung, atau 3 huruf depan nama)
def singkat(nama):
    m = re.search(r'\(([^)]+)\)', nama)
    if m:
        return m.group(1).strip()
    else:
        # Jika tidak ada inisial, ambil 3 huruf depan setiap kata
        return ''.join([w[:3].capitalize() for w in nama.split() if w])[:8]

# Hitung kombinasi keterlibatan residen
def extract_resident_pairs(res_str):
    names = [singkat(r.strip()) for r in res_str.replace('\n', ',').split(',') if r.strip()]
    pairs = list(itertools.combinations(sorted(set(names)), 2))
    return pairs

pair_counter = Counter()
for res in data['Residen']:
    pairs = extract_resident_pairs(res)
    pair_counter.update(pairs)

# Ambil 5 kombinasi residen paling sering
top_pairs = pair_counter.most_common(5)
pair_labels = [' & '.join(pair) for pair, _ in top_pairs]
pair_counts = [count for _, count in top_pairs]

# Gabungkan data untuk grafik
df_plot = pd.DataFrame({
    'Kombinasi': pair_labels,
    'Jumlah': pair_counts
})

# Plot grafik
plt.figure(figsize=(8, 4))
ax = sns.barplot(
    data=df_plot,
    x='Jumlah', 
    y='Kombinasi',
    palette=sns.color_palette("Greens", len(df_plot))
)
plt.title("5 Kombinasi Residen Paling Sering Terlibat (Inisial)", fontsize=13, fontweight='bold')
plt.xlabel("Jumlah Keterlibatan", fontsize=11)
plt.ylabel("Kombinasi Residen", fontsize=11)
ax.tick_params(axis='y', labelsize=11)

# Tambahkan label jumlah di ujung batang
for i, v in enumerate(df_plot['Jumlah']):
    ax.text(v + 0.2, i, str(v), color='black', va='center', fontsize=10)

plt.subplots_adjust(left=0.28, right=0.98, top=0.88, bottom=0.15)
plt.show()
