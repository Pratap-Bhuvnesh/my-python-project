from turtle import shape

import numpy as np

# 2D Array
matrix  = np.array([
    [2,4,6,8,10],
    [22,34,45,67,90]
])
print(type(matrix ))
print("2D Array:", matrix )
print("2D Array Shape:", np.shape(matrix ))
print("Arrays dimensions:row, column",matrix.shape)
print("Number of dimensions:", matrix.ndim)
print("Total number of elements:", matrix.size)
print("Data type:", matrix.dtype)