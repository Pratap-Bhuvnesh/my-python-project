import numpy as np

""" print(np.zeros((3,4)))
print(np.ones((2,5)))
print(np.eye(4))
print(np.random.rand(2,3))
print(np.random.randint(1,100,size=(3,4)))

print("Array Slicing")
arr = np.array([10,20,30,40,50,60])
print(arr[1:4])
print(arr[:3])
print(arr[3:])
"""

print("#2D Indexing")
matrix = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

print(matrix[0,1])
print(matrix[2,2])
print(matrix[:,1])
print(matrix[1,:])

print("#Mathematical Operations")
a = np.array([1,2,3])
b = np.array([4,5,6])
c = np.array([7,8,9])

print(a+b)
print(a-b-c)
print(a*b)
print(a/b)

print("#Scalar Operations")
arr = np.array([10,20,30])

print(arr+5)
print(arr*2)
print(arr/10)

print("#Aggregate Functions")
arr = np.array([10,20,30,40])

print(np.sum(arr))
print(np.mean(arr))
print(np.max(arr))
print(np.min(arr))
print(np.std(arr))

print("#Reshaping Arrays")
arr = np.arange(12)

print(arr)

print(arr.reshape(3,4))

print("#Broadcasting")
arr = np.array([1,2,3])
print(arr + 5)

print("#Python List")
numbers = [1,2,3,4,5]

result = []

for i in numbers:
    result.append(i*2)

print(result)

print("#NumPy Array")
arr = np.array([1,2,3,4,5])

print(arr*2)
