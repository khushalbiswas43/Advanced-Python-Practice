import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 25, 30]

categories = ['A', 'B', 'C']
values = [10, 15, 7]

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(x, y)
axes[0].set_title("Line Plot")

axes[1].bar(categories, values)
axes[1].set_title("Bar Chart")

plt.show()