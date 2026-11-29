import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("ecoli_clean.csv")

dfg=df[df['Feature_Type'].str.contains('gene|CDS',case=False,na=False)].copy()
if dfg.empty:
    dfg=df.copy()
m = dfg.nsmallest(10, 'Sequence_Length').copy()

l=[]
for i,j in m.iterrows():
    n=str(j['Gene_Name'])
    if pd.notnull(j['Gene_Name']):
        l.append(f"{n}({int(j['Start_Position'])})")
    else:
        l.append(f"Gene_{i+1}")

m['Display_Label']=l
plt.figure(figsize=(8, 5))
plt.barh(m['Display_Label'].astype(str), m['Sequence_Length'], color='darkolivegreen')
plt.gca().invert_yaxis()
plt.title('Top 10 Shortest Features in E. coli Dataset', fontsize=14)
plt.xlabel('Sequence Length')
plt.ylabel('Gene Identifier')
plt.grid(axis='x', linestyle='--')
plt.savefig('graph5', dpi=300)
plt.show()
