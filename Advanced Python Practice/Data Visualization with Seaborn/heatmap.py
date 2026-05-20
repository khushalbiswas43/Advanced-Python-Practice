import seaborn as sns
import matplotlib.pyplot as plt

# dataset seaborn ke pass kai data hote hai store. 
# df = sns.load_dataset('penguins')
df = sns.load_dataset('tips')

# corr() iska name co - relation
# co - relation kya karta wo hame ek number deta hain wo bata hain kon si value kis value se kitni jada relatide hai wo kya batata hai co - relation, coefficient, variation, friction, viscosity, restitution. kaise pata chalta hai ki wo kitna relative hai wo pata chalta hai agar value 1 aai hai to wo relative or 0 aata hai to wo relative nahi hain.

print(df.corr(numeric_only=True))

sns.heatmap(df.corr(numeric_only=True), annot=True)

# numeric_only=True iska use hota hai number values ko hi select kare baki kisi values ko na le.

# annot=True ka use kiya jata hai andar values dikhani hai ya nahi kabhi-kabhi iska use kiya jata hai andar na dikhani hai values bahut jada hoti hai tabh.

plt.show()