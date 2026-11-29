import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("ecoli_clean.csv")
c=df['Feature_Type'].value_counts()
plt.figure(figsize=(7,7))
plt.pie(c,labels=c.index,colors=['#3E421B','#808000', '#556B2F', '#6B8E23', '#636B2F', '#4D4D00','#A3A96C'])
plt.title('Proportion of Feature Types in Cleaned Dataset', fontsize=14)
plt.show()