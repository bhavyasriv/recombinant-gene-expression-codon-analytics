import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("ecoli_clean.csv")
fc=df['Feature_Type'].value_counts()
plt.figure(figsize=(8,5))
fc.plot(kind='bar',color='darkolivegreen')
plt.title('Distribution of Feature Types in E. coli Genome', fontsize=14)
plt.xlabel('Feature Type')
plt.ylabel('Count (Number of Features)')
plt.grid(axis='y', linestyle='--')
plt.savefig('graph1.png', dpi=300)
plt.show()