from numpy import *

arr1 = array([1,2,3,4,5])
arr2 = array([6,1,9,3,2])

arr = arr1 + arr2

print(arr)  # [ 7  3 12  7  7]


arr1 = array([1,2,3,4,5])
print(sin(arr1))   # [ 0.84147098  0.90929743 -0.7568025  -0.7568025  0.95892427 ]


arr1 = array([1,2,3,4,5])
print(sqrt(arr1))   # [1.         1.41421356 1.73205081 2.         2.23606798]





arr1 = array([1,2,3,4,5])
print(sum(arr1))  #15

from numpy import *

# Minimum value
arr1 = array([1,2,3,4,5])
print(min(arr1))   #1


# Maximum value
arr1 = array([1,2,3,4,5])
print(max(arr1))  #5


# Concatenate two arrays
arr1 = array([1,2,3,4,5])
arr2 = array([6,1,9,3,2])
print(concatenate([arr1,arr2]))   # [1 2 3 4 5 6 1 9 3 2]


# arr2 refers to same memory as arr1
arr1 = array([2,6,8,1,3])
arr2 = arr1

print(arr1)  # [2 6 8 1 3]

print(arr2)  # [2 6 8 1 3]


print(id(arr1))   #2511618744528

print(id(arr2))  #2511618744528

arr1 = array([2,6,8,1,3])
arr2 = arr1.copy()   # creates new array in memory

arr1[1] = 7          # modify arr1

print(arr1)  # [2 7 8 1 3]

print(arr2)  # [2 6 8 1 3]  


print(id(arr1)) # 2511618745296
print(id(arr2)) # 2511618745008

