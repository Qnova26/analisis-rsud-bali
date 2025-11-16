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

print("Kolom yang tersedia:")
print(df.columns.tolist())

# Cari kolom yang mungkin berisi data komorbid
komorbid_column = None
for col in df.columns:
    if isinstance(col, str) and ('komorbid' in col.lower() or 'diagnosa' in col.lower() or 'penyakit' in col.lower()):
        komorbid_column = col
        break

if komorbid_column:
    print(f"\nMenggunakan kolom: {komorbid_column}")
    komorbid_counts = df[komorbid_column].value_counts().head(5)
    # Pisahkan label terpanjang menjadi dua baris
    labels = list(komorbid_counts.index)
    max_idx = max(range(len(labels)), key=lambda i: len(str(labels[i])))
    label = str(labels[max_idx])
    if len(label) > 50:
        # Cari spasi terdekat di sekitar tengah string
        mid = len(label) // 2
        before = label.rfind(' ', 0, mid)
        after = label.find(' ', mid)
        split_at = before if (mid - before) < (after - mid) and before != -1 else after
        if split_at != -1:
            label_new = label[:split_at] + '\n' + label[split_at+1:]
            labels[max_idx] = label_new
    plt.figure(figsize=(6,6))
    plt.pie(komorbid_counts, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title("Distribusi Komorbid Pasien Vaskuler")
    plt.tight_layout()
    plt.show()
else:
    print("\nKolom komorbid tidak ditemukan. Mencoba menggunakan kolom 'Diagnosa'...")
    if 'Diagnosa' in df.columns:
        diagnosa_counts = df['Diagnosa'].value_counts().head(5)
        labels = list(diagnosa_counts.index)
        max_idx = max(range(len(labels)), key=lambda i: len(str(labels[i])))
        label = str(labels[max_idx])
        if len(label) > 50:
            mid = len(label) // 2
            before = label.rfind(' ', 0, mid)
            after = label.find(' ', mid)
            split_at = before if (mid - before) < (after - mid) and before != -1 else after
            if split_at != -1:
                label_new = label[:split_at] + '\n' + label[split_at+1:]
                labels[max_idx] = label_new
        plt.figure(figsize=(6,6))
        plt.pie(diagnosa_counts, labels=labels, autopct='%1.1f%%', startangle=140)
        plt.title("Distribusi Diagnosa Pasien Vaskuler")
        plt.tight_layout()
        plt.show()
    else:
        print("Kolom 'Diagnosa' juga tidak ditemukan. Silakan periksa struktur data Excel.")
