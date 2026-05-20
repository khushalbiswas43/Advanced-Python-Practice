import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 25, 30]

plt.plot(x, y, color='blue', linewidth=2, linestyle="--", marker='o', markersize=8, markerfacecolor='red')
plt.title("Simple Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()