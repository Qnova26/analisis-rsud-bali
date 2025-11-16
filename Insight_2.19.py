import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Data simulasi - top 10 kombinasi diagnosa dan tindakan
data = {
    'Diagnosa': [
        'DMDF Wagner IV', 'CKD Stage V', 'Gangrene Pedis', 'AVF Dysfunction',
        'Ulcer Diabetikum', 'CKD + DM', 'PAD Rutherford III', 'Infeksi Luka Kaki',
        'Iskemia Kritis', 'Fasciitis Necroticans'
    ],
    'Tindakan': [
        'AVF BCS', 'CDL Tunneling', 'Debridement', 'Revisi AVF',
        'Debridement', 'AVF BCS', 'Femoral D', 'Debridement',
        'Amputasi Minor', 'Fasciotomy'
    ],
    'Frekuensi': [10, 8, 7, 6, 6, 5, 4, 4, 3, 3]
}

df = pd.DataFrame(data)

# Tambahkan singkatan manual
df['D_short'] = ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9', 'D10']
df['T_short'] = ['T1', 'T2', 'T3', 'T4', 'T3', 'T1', 'T5', 'T3', 'T6', 'T7']

# Pivot untuk heatmap
pivot = df.pivot(index='D_short', columns='T_short', values='Frekuensi')

# Plot heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu", linewidths=0.5)
plt.title("Heatmap Kombinasi Diagnosa dan Tindakan (Singkatan)", fontsize=14)
plt.xlabel("Tindakan")
plt.ylabel("Diagnosa")
plt.tight_layout()
plt.show()
