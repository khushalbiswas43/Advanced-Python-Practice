import seaborn as sns
import matplotlib.pyplot as plt

# dataset seaborn ke pass kai data hote hai store. 
# df = sns.load_dataset('penguins')
df = sns.load_dataset('tips')
print(df.head())

sns.barplot(x="day", y="total_bill", data = df)

plt.show()