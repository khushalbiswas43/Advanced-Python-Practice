import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(1000)

# Boxplot ka istmal OutLies ko dikhane ke Liye hota hai
plt.boxplot(data)
plt.title("Simple Boxplot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()