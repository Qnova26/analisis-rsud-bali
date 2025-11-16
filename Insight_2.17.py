import pandas as pd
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

# Cek apakah kolom 'Residen' ada, jika tidak tampilkan kolom yang tersedia
if 'Residen' in df.columns:
    residen_isi = df['Residen'].notna().value_counts()
    labels = ['Ada Residen', 'Tidak Dicatat']

    plt.figure(figsize=(6,6))
    plt.pie(residen_isi, labels=labels, autopct='%1.1f%%')
    plt.title("Persentase Tindakan Disertai Nama Residen")
    plt.tight_layout()
    plt.show()
else:
    print("Kolom 'Residen' tidak ditemukan. Kolom yang tersedia:")
    print(df.columns.tolist())
