import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("ecoli_clean.csv")
dff=df.iloc[:100].copy()
plt.figure(figsize=(8,5))
plt.plot(dff.index,dff['Sequence_Length'],color='darkolivegreen',marker='*',markersize=3,)
plt.title('Sequence Length Variation Across First 100 Genome Features', fontsize=14)
plt.xlabel('Feature Index')
plt.ylabel('Sequence Length')
plt.grid(True, linestyle='--')
plt.savefig('graph9.png', dpi=300)
plt.show()