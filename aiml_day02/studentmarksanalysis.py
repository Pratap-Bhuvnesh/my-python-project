import numpy as np

#marks = np.array([78,88,95,64,70,85,91,60])
marks = np.random.randint(1, 100, size=8) #Create a NumPy array containing numbers from 1 to 100.
print("Marks:", marks)
print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))
print("Passed:", np.sum(marks >= 70))
print("Failed:", np.sum(marks))
print("Standard Deviation:", np.std(marks))
print("Even Numbers:", np.sum(marks[marks%2==0])) #Find the sum of all even numbers in the array.
#Reshape the array into a 10×10 matrix.
reshapedmarks = np.random.randint(1, 100, size=100).reshape(10, 10)
print("Reshaped Marks (10x10):\n", reshapedmarks)
print("max value in 2D:", np.max(reshapedmarks))
print("max value in 2D columnwise:", np.max(reshapedmarks,axis=0)) #Find the maximum value in each column of the 2D array.
print("average value in 2D columnwise:", np.mean(reshapedmarks,axis=0)) #Find the average value in each column.
reshapedmarks[reshapedmarks > 25] = 0
print("Replace all values greater than 25 with 0:\n", reshapedmarks)
#print("Reshaped Marks (10x10):\n", np.where(reshapedmarks > 25, reshapedmarks, 0))
print("Count greater than 10:\n", len(reshapedmarks[reshapedmarks>10]))#Count how many values are greater than 10.
print("Flatten a 2D array into a 1D array:\n", reshapedmarks.flatten()) # Flatten the 2D array into a 1D array.
print("Identity matrix of size 6X6.:\n", np.eye(6)) # Create an identity matrix of size 6×6.