import numpy as np

# create numpy array using a list
array1 = np.array([2, 4, 6, 8])
print(array1)

import numpy as np

# create an array with 4 elements filled with zeros
array1 = np.zeros(4)
array2 = np.ones(4)
print(array1)
print(array2)

import numpy as np

# create an array with values from 0 to 4
array1 = np.arange(15,30)
print("Using np.arange(5):", array1)

# create an array with values from 1 to 8 with a step of 2
array2 = np.arange(0, 90, 5)

print("Using np.arange(1, 9, 2):",array2)

import numpy as np

# generate an array of 5 random numbers
array1 = np.random.rand(5)

print(array1)

import numpy as np

# create a 2D array with 2 rows and 4 columns
array1 = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8]])

print(array1)

import numpy as np

# create 2D array with 2 rows and 3 columns filled with zeros
array1 = np.zeros((2, 5))

print("2-D Array: ")
print(array1)

# create 3D array with dimensions 2x3x4 filled with zeros
array2 = np.zeros((5, 3, 2))

print("\n3-D Array: ")
print(array2)

import numpy as np

# create a 2D array of 2 rows and 2 columns of random numbers
array1 = np.random.rand(2, 2)

print("2-D Array: ")
print(array1)

# create a 3D array of shape (2, 2, 2) of random numbers
array2 = np.random.rand(4, 2, 2)

print("\n3-D Array: ")
print(array2)

import numpy as np

# create an array of integers
int_array = np.array([-3, -1, 0, 1], dtype='int32')

# create an array of floating-point numbers
float_array = np.array([0.1, 0.2, 0.3], dtype='float32')

# create an array of complex numbers
complex_array = np.array([1+2j, 2+3j, 3+4j])

# check the data type of int_array
print(int_array.dtype)  # prints int64

# check the data type of float_array
print(float_array.dtype)  # prints float64

# check the data type of complex_array
print(complex_array.dtype)  # prints complex128

import numpy as np

# create an array of integers
int_array = np.array([1, 3, 5, 7])

# convert data type of int_array to float
float_array = int_array.astype('float')

# print the arrays and their data types
print(int_array, int_array.dtype)
print(float_array, float_array.dtype)

linspace_arr = np.linspace(0, 1, 4)
print(linspace_arr)

arr = np.array([1, 2, 3, 4,5,6,7])
# reshaped = arr.reshape(2, 3)
# print(reshaped)

mean = np.mean(arr)      # 2.5
median = np.median(arr)  # 2.5
std = np.std(arr)
print(mean,median,std)

total = np.sum(arr)  # 10
minimum = np.min(arr)  # 1
maximum = np.max(arr)
print(total,minimum,maximum)

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
dot_product = np.dot(a, b)
print(dot_product)

print('Array: ',arr)
condition = np.where(arr > 2 , "Alive", "Dead")  # ['No', 'No', 'Yes', 'Yes']
print(condition)


arr1 = np.array([1, 2])
arr2 = np.array([3, 4])
concatenated = np.concatenate((arr1, arr2))  # [1 2 3 4]
vstacked = np.vstack((arr1, arr2))  # [[1 2], [3 4]]
hstacked = np.hstack((arr1, arr2))
print(vstacked,hstacked,concatenated)