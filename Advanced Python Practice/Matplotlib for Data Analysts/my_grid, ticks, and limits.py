import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 25, 30]

plt.plot(x, y)

plt.grid(True)

# Axis Limits
plt.xlim(0, 5)
plt.ylim(0,30)

# Customer Ticks
plt.xticks([1, 2, 3, 4])
plt.yticks([10, 20, 30])

plt.show()