import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 25, 30]

# Styles (One Line Magic)
# plt.style.use('ggplot')
# plt.style.use('seaborn-v0_8')
plt.style.use('dark_background')
# plt.style.use('classic')

plt.scatter(x, y, s=100, c='red', alpha=0.3, edgecolors='black')
plt.title("Simple Scatter Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()