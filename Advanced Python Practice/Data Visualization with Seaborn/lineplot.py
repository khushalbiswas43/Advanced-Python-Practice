import seaborn as sns
import matplotlib.pyplot as plt

# dataset seaborn ke pass kai data hote hai store. 
# df = sns.load_dataset('penguins')
df = sns.load_dataset('tips')
print(df.head())

sns.lineplot(x="size", y="tip", data = df)

plt.show()