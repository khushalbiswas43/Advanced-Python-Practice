import seaborn as sns
import matplotlib.pyplot as plt

# dataset seaborn ke pass kai data hote hai store. 
# df = sns.load_dataset('penguins')
df = sns.load_dataset('tips')
print(df.head())

# sns.scatterplot(x="total_bill", y="tip", data = df, hue='sex')

sns.scatterplot(x="total_bill", y="tip", data = df, hue='size')

plt.show()