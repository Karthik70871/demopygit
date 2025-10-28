from array import *

arr = array('i', [])  # create empty integer array

n = int(input("Enter the length of the array"))  # 5

for i in range(n):
    x = int(input("Enter the next value"))  
    arr.append(x)

print(arr)  # array('i', [10, 20, 30, 40, 50])  

val = int(input("Enter the value for search"))  #30

k = 0
for e in arr:
    if e == val:
        print(k)  #2
        break
    k += 1

print(arr.index(val))  # 2 other way of getting index value using index function
