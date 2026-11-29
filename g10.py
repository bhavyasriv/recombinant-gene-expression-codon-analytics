import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("ecoli_clean.csv")
col=['Start_Position', 'End_Position', 'Sequence_Length', 'GC_Content', 'CAI_Score']
dff= df[col].dropna()
m=dff.corr()
plt.figure(figsize=(8,5))
sns.heatmap(m,cmap='crest',annot=True,fmt='.2f',linewidths=0.5,cbar_kws={'label':'Pearson Correlation'})
plt.title('Correlation Heatmap of Genomic Features', fontsize=14)
plt.savefig('graph10.png', dpi=300)
plt.show()