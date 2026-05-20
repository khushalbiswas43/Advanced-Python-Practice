import matplotlib.pyplot as plt
import numpy as np

# Ye Pants ka Size hai
sizes = [40, 36, 28]
labels = ['XXL', 'XL', 'L']

plt.pie(sizes, labels=labels, autopct='%d%%', startangle=140)

# autopct='%1.1f%%' se percentage show  hoti float value wali agar aap ko normal percentage chahiye to app ye Likhege autopct='%d%%', startangle=140 se pie chart ko rotate kar sakte hain

plt.title("Simple Pie Chart")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()