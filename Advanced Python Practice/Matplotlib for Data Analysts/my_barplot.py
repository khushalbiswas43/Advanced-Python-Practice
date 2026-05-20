import matplotlib.pyplot as plt
import numpy as np

categories = ['A', 'B', 'C']
values = [10, 15, 7]

plt.bar(categories, values, color=['blue', 'orange', 'green'], edgecolors='black',alpha=0.2)
plt.title("Simple Bar Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()