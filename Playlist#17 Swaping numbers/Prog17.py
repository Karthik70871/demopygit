# Method 1: Using Temporary Variable
a = 5
b = 6
temp = a
a = b
b = temp
print(a)       # 6
print(b)       # 5

# Method 2: Using Arithmetic (Sum and Difference)
a = 5
b = 6
a = a + b      # a = 5 + 6 = 11
b = a - b      # b = 11 - 6 = 5
a = a - b      # a = 11 - 5 = 6
print(a)       # 6
print(b)       # 5

# Method 3: Using XOR Bitwise Operator
a = 5
b = 6
a = a ^ b      # a = 5 ^ 6 = 3
b = a ^ b      # b = 3 ^ 6 = 5
a = a ^ b      # a = 3 ^ 5 = 6
print(a)       # 6
print(b)       # 5

# Method 4: Using Python Multiple Assignment
a = 5
b = 6
a, b = b, a
print(a)       # 6
print(b)       # 5
