import numpy as np
# # These are common ways numeric data is created.
# a = np.array([1, 2, 3, 4]) # np.array() is a function in NumPy that creates an array from a given list or sequence. In this case, it creates a 1D array with the elements 1, 2, 3, and 4.

# # print(type(a))

# b = np.zeros(5) # np.zeros() creates an array filled with zeros. The argument specifies the shape of the array. In this case, it creates a 1D array with 5 elements, all initialized to zero.

# c = np.ones(3) # np.ones() creates an array filled with ones. The argument specifies the shape of the array. In this case, it creates a 1D array with 3 elements, all initialized to one.

# d = np.arange(1, 6) # np.arange() creates an array with a range of values. The arguments specify the start, stop, and step values. In this case, it creates a 1D array with values from 1 to 5.

# # Vectorized Operations
# print(a + 10) # This adds 10 to each element of the array 'a'. The result is a new array where each element is the original element plus 10. So, it will return [11, 12, 13, 14].

# print(a * 2) # This multiplies each element of the array 'a' by 2. The result is a new array where each element is the original element multiplied by 2. So, it will return [2, 4, 6, 8].

# print(a > 1) # This performs an element-wise comparison of the array 'a' with the value 1. It returns a boolean array where each element is True if the corresponding element in 'a' is greater than 1, and False otherwise. So, it will return [False, True, True, True].

# print(a)# [1 2 3 4]
# print(b)# [0. 0. 0. 0. 0.]
# print(c)# [1. 1. 1.]
# print(d)# [1 2 3 4 5]

# Two and Three Dimensional Arrays
matrix = np.array([[1, 2], [3, 4]])
tensor = np.array([[1, 2], [3, 4], [5, 6]])

print(matrix) # This will print the 2D array (matrix) which is [[1, 2], [3, 4]].

print(tensor) # This will print the 3D array (tensor) which is [[1, 2], [3, 4], [5, 6]].