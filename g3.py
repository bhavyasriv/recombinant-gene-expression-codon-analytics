import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("ecoli_clean.csv")
plt.figure(figsize=(8, 4))
sns.boxplot(x=df['Start_Position'], color='darkolivegreen')
plt.title('Boxplot of Feature Genomic Start Positions', fontsize=14)
plt.xlabel('Genomic Start Position')
plt.grid(axis='x', linestyle='--')
plt.savefig('graph3.png', dpi=300)
plt.show()