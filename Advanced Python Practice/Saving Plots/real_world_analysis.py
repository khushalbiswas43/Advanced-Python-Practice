import os
import matplotlib.pyplot as plt
import numpy as np

folder = os.path.dirname(__file__)

path = os.path.join(folder, 'daily_sales.png')

days = np.arange(1, 11)
sales_in_cr = np.array([2.5, 3.0, 4.2, 5.1, 6.0, 7.8, 8.5, 9.0, 1.2, 11.5])

plt.figure(figsize=(10, 5))
plt.style.use('fast')
plt.plot(days, sales_in_cr, marker='o', color='blue', label='Sales in Crores')
plt.title('Daliy Sales Over 10 Days')
plt.grid(True)
plt.xlabel('Days')
plt.ylabel('Sales (in Crores)')
plt.savefig(path)
plt.show()