import pandas as pd
import seaborn as sns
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

# Hitung 10 tindakan terbanyak
tindakan_counts = df['Tindakan'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=tindakan_counts.values, y=tindakan_counts.index, palette='viridis')
plt.title("10 Tindakan Operasi Terbanyak")
plt.xlabel("Jumlah")
plt.ylabel("Tindakan")
plt.tight_layout()
plt.show()
