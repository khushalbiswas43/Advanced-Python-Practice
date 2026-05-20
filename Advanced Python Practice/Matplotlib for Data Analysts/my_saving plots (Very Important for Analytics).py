import os
import matplotlib.pyplot as plt
# import numpy as np

folder = os.path.dirname(__file__)

# path = os.path.join(folder, "plot.png")

# x = [1, 2, 3, 4, 5]
# y = [10, 20, 25, 25, 30]

# plt.plot(x, y)

# plt.savefig(path, bbox_inches="tight", dpi=300, transparent=False)

# transparent=False → normal background

# Different Formats me Save
# PNG
# path = os.path.join(folder, "plot.png")

# JPG
# path = os.path.join(folder, "plot.jpg")

# PDF
# path = os.path.join(folder, "plot.pdf")

# SVG
# path = os.path.join(folder, "plot.svg")

# plt.plot([1,2,3], [4,5,6])

# plt.savefig(path, bbox_inches="tight", dpi=300, transparent=False)

# Specific Folder me Save
# plt.savefig(r"C:\Users\asus\OneDrive\Desktop\plot.png")

# plt.show()

print(os.getcwd())