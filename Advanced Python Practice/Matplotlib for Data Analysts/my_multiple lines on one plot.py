import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 25, 30]

y2 = [12, 18, 22, 28, 32]

plt.plot(x, y, label="Product A")
plt.plot(x, y2, label="Product B")
plt.legend()
plt.show()