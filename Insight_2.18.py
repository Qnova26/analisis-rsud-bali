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

# Filter data tindakan amputasi
tindakan_col = 'Tindakan' if 'Tindakan' in df.columns else df.columns[-1]  # fallback jika nama kolom berbeda
amputasi_df = df[df[tindakan_col].str.contains("Amputasi", case=False, na=False)]
amputasi_counts = amputasi_df[tindakan_col].value_counts()

plt.figure(figsize=(10,6))
plt.barh(amputasi_counts.index, amputasi_counts.values, color='mediumseagreen')
plt.title("Jumlah Amputasi Minor dan Mayor")
plt.xlabel("Jumlah")
plt.ylabel("Tindakan Amputasi")
plt.tight_layout()
plt.show()
