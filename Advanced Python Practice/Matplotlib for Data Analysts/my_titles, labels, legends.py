import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 25, 30]

plt.plot(x, y, label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.legend() 
plt.show()

# plt.lengend() kya use hai ye hai
# label="Line 1" → पहली line का नाम
# label="Line 2" → दूसरी line का नाम
# plt.legend() → graph पर इन names को दिखाता है

# Without plt.legend() → labels दिखाई नहीं देंगे।