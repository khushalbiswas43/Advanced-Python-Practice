import seaborn as sns
import matplotlib.pyplot as plt

# dataset seaborn ke pass kai data hote hai store. 
# df = sns.load_dataset('penguins')
df = sns.load_dataset('tips')
print(df.head())

# Boxplot ka istmal OutLies ko dikhane ke Liye hota hai
# ek boxplot me jo center align line hoti hain wo hoti hain median dikhata hai or jo bottom of the box hota hai 20.5 percent tile upper jo hota hai 17.5 percent tile dekhata ek jaga.
sns.boxplot(x="day", y="total_bill", data = df)

plt.show()