import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("ecoli_clean.csv")
plt.scatter(df['Start_Position'], df['End_Position'], color='darkolivegreen')
plt.title('Genomic Start Position vs End Position', fontsize=14)
plt.xlabel('Start Position')
plt.ylabel('End Position')
plt.grid(True, linestyle='--')
plt.savefig('graph7.png', dpi=300)
plt.show()