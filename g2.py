import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("ecoli_clean.csv")
plt.figure(figsize=(8,5))
plt.hist(df['Sequence_Length'].dropna(),color='darkolivegreen',edgecolor='black')
plt.title('Sequence Length Distribution',fontsize=14)
plt.xlabel('Sequence Length- No of Base pairs')
plt.ylabel("Frequency")
plt.savefig('graph2.png', dpi=300)
plt.show()