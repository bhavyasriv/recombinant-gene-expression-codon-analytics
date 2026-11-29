import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("ecoli_clean.csv")
t=df['Feature_Type'].value_counts().head(4).index
dff=df[df['Feature_Type'].isin(t)]
plt.figure(figsize=(8,5))
sns.boxplot(x='Feature_Type',y='Sequence_Length',data=dff,palette=['#3E421B','#808000', '#556B2F', '#6B8E23'])
plt.title('Sequence Length Comparison Across Feature Types', fontsize=14)
plt.xlabel('Feature Type')
plt.ylabel('Sequence Length')
plt.grid(axis='y', linestyle='--')
plt.savefig('graph8.png',dpi=300)
plt.show()