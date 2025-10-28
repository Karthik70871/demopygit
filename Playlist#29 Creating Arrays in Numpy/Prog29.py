from numpy import *

#  Creating an array with specific type
arr = array([1, 2, 3, 4, 5], float)  
print(arr.dtype)  # float64      
print(arr)        # [1. 2. 3. 4. 5]

#  linspace , generates evenly spaced numbers between start and end
arr = linspace(0, 15, 6)  
print(arr)        # [ 0.  3.  6.  9. 12. 15.]

#  arange , generates numbers in a range with step size
arr = arange(1, 25, 2)  
print(arr)        # [ 1  3  5  7  9 11 13 15 17 19 21 23]

#  logspace , generates numbers spaced evenly on a log scale
arr = logspace(1, 4, 5) 
print(arr)                
print('%.2f' % arr[4])    # format last element to 2 decimal places

#  ones , creates an array of all ones
arr = ones(5, int)  
print(arr)        # [1 1 1 1 1]

#  zeros , creates an array of all zeros 
arr = zeros(5, float)
print(arr)        # [0. 0. 0. 0. 0.]
