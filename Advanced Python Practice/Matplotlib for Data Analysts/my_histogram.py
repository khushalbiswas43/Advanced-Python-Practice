import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(1000)

plt.hist(data, bins=3, color='blue', edgecolor='black', alpha=0.2)
plt.title("Simple Histogram")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()