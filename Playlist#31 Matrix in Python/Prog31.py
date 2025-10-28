from numpy import *

# 2D Array Example
arr1 = array([
                [1,2,3],
                [4,5,6]
             ])

print(arr1.ndim)     # 2  
print(arr1.shape)    # (2, 3)  Rows x Columns
print(arr1.size)     # 6   Total number of elements

arr2 = arr1.flatten()
print(arr2)          # [1 2 3 4 5 6]  



arr1 = array([
                [1,2,3,6,2,9],
                [4,5,6,7,5,3]
             ])

arr2 = arr1.flatten()
print(arr2)          # [1 2 3 6 2 9 4 5 6 7 5 3]

arr3 = arr1.reshape(2,2,3)
print(arr3)          
# [[[1 2 3]
#   [6 2 9]]
#
#  [[4 5 6]
#   [7 5 3]]]



m = matrix('1 2 3; 6 4 5; 1 6 7')
print(m.max())       # 7

# Matrix Multiplication
m1 = matrix('1 2 3; 6 4 5; 1 6 7')
m2 = matrix('1 2 3; 6 8 5; 2 6 7')

m3 = m1 * m2
print(m3)

#[[19 36 34]
 #[40 74 73]
 #[51 92 82]]
