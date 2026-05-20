import os
import matplotlib.pyplot as plt
import numpy as np
import matplotlib

folder = os.path.dirname(__file__)

# path = os.path.join(folder, "my_plot_png.png")

path = os.path.join(folder, "my_plot.pdf")

# Generate some data
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Create a plot
plt.figure(figsize=(8, 4))

# plt.style.use('grayscale')
plt.style.use('_mpl-gallery')

# X and Y lables
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.plot(x, y, label='Sine Wave')
plt.title('Sine Wave Plot')
plt.savefig(path) 
plt.show()

# kon kon se style hote hai matplotlib ise print se sare name aajate hai
# print(matplotlib.style.available)